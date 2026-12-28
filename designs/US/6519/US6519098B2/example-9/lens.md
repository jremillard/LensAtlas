# Endoscope objective with a gradient-index lens, 2 elements, 1.11 mm

- lens: US6519098B2/example-9
- source: US6519098B2
- example: embodiment 9
- type: endoscope objective
- elements: 2
- surfaces: sphere, even asphere
- materials: gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.11
- numerical_aperture: 0.01
- half_field_deg: 49.15
- wavelength_um: 0.58756, 0.65627, 0.48613
- reading: AI

## Description

A tiny wide-angle objective for the tip of an endoscope. It sees 98.3 degrees with two lenses,
because the index of one of them changes with the distance from the axis. By Olympus, from the
patent "Objective lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ + N3 r⁶ in the material, where r is the distance from
  the axis in mm. The index does not change along z.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.

## System

- Object at a distance of 14 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.01.
- Fields, object height in mm as (x, y): (0, 0), (0, 8.10), (0, 11.33), (0, 16.19).
- Wavelengths: 0.58756, 0.65627, 0.48613 um. The main one is 0.58756 um.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.3941 | gradient 1 |  |
| 2 | sphere | 1.7035 | 1.0045 | air |  |
| 3 | sphere | infinity | 0.1000 | air | stop |
| 4 | even asphere | 2.3343 | 2.7508 | 1.72916 / 54.68 |  |
| 5 | even asphere | -1.3745 | 2.0797 | air |  |
| 6 | sphere | infinity |  |  | image |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.58756 | 1.70000 | 0.53850e-1 | -0.25175e-4 | -0.19807e-2 |
| 1 | 0.65627 | 1.69300 | 0.55466e-1 | -0.25931e-4 | -0.20401e-2 |
| 1 | 0.48613 | 1.71633 | 0.50081e-1 | -0.23413e-4 | -0.18420e-2 |

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 0.60639e-1 | -0.86398 | -0.85186 |
| 5 | 0 | 0.33872e-1 | 0.71755e-1 | -0.27664e-1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.11 | mm | 0.005 | printed | head of the table |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- Image height: 0.9 mm.
- The numbers 1/V10, 1/V00 and so on behind the table. See [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.0063 mm RMS on the axis and 0.008 mm or less over the field.
- The patent does not print the distance to the image. The last thickness is the calculated paraxial
  focus.
- The object height 16.19 is calculated from the printed field angle of 98.3 deg. The image is then
  0.87 mm high. Printed is 0.9, so the patent may count the angle differently, and this value is not
  compared.
- Aspheric coefficients come with P = 1 in the patent, which is a sphere: K = 0.
