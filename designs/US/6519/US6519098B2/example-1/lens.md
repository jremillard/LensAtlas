# Endoscope objective with a gradient-index lens, 2 elements, 1.07 mm

- lens: US6519098B2/example-1
- source: US6519098B2
- example: embodiment 1
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.07
- numerical_aperture: 0.0115
- half_field_deg: 56.55
- wavelength_um: 0.58756, 0.65627, 0.48613
- reading: AI

## Description

A tiny wide-angle objective for the tip of an endoscope. It sees 113.1 degrees with two lenses,
because the index of one of them changes with the distance from the axis. By Olympus, from the
patent "Objective lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ + N3 r⁶ in the material, where r is the distance from
  the axis in mm. The index does not change along z.

## System

- Object at a distance of 11.8 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.0115.
- Fields, object height in mm as (x, y): (0, 0), (0, 8.14), (0, 11.39), (0, 16.27).
- Wavelengths: 0.58756, 0.65627, 0.48613 um. The main one is 0.58756 um.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.3000 | 1.48749 / 70.21 |  |
| 2 | sphere | 1.2764 | 1.2646 | air |  |
| 3 | sphere | infinity | 0.5196 | air | stop |
| 4 | sphere | -11.2580 | 1.8811 | gradient 1 |  |
| 5 | sphere | -1.6678 | 2.1163 | air |  |
| 6 | sphere | infinity |  |  | image |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.58756 | 1.72000 | -0.87464e-1 | 0.44719e-2 | 0.37403e-2 |
| 1 | 0.65627 | 1.71540 | -0.88776e-1 | 0.45390e-2 | 0.37964e-2 |
| 1 | 0.48613 | 1.73072 | -0.84403e-1 | 0.43154e-2 | 0.36094e-2 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.07 | mm | 0.005 | printed | head of the table |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- Image height: 0.97 mm.
- The numbers 1/V10, 1/V00 and so on behind the table. See [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.0034 mm RMS on the axis and 0.005 mm or less over the field.
- The second gradient number at 0.65627 um (C line) is printed as 0.45390e+2. The minus sign of the
  power is missing, as the neighbors 0.44719e-2 and 0.43154e-2 show. It is corrected.
- The radius of the last surface is printed as 1.6678. The focal length and the printed IH/r4 =
  -0.612 both need -1.6678. With it the focal length is 1.071, printed is 1.07. The sign is
  corrected.
- The patent does not print the distance to the image. The last thickness is the calculated paraxial
  focus.
- The object height 16.27 is calculated from the printed field angle of 113.1 deg. The image is then
  0.91 mm high. Printed is 0.97, so the patent may count the angle differently, and this value is
  not compared.
