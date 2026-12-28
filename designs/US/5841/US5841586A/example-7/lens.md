# Zoom lens with a gradient-index lens, 4.83 to 14.38 mm, f/2.8

- lens: US5841586A/example-7
- source: US5841586A
- example: embodiment 7
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.83, 8.29, 14.38
- f_number: 2.8, 3.0, 3.9
- half_field_deg: 35.1, 21.25, 12.4
- wavelength_um: 0.58756, 0.65627, 0.48613, 0.43584
- reading: AI

## Description

A zoom lens for a video camera. Its last moving group is one thick gradient-index lens. By Olympus,
from the patent "Optical system", which uses lenses whose index changes with the distance from the
axis against color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ + N3 r⁶ in the material, where r is the distance from
  the axis in mm. The index does not change along z. The table of the gradients gives the numbers
  for four wavelengths.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter 1.725.
- Fields, field angle in deg as (x, y): (0, 0), (0, 24.57), (0, 35.1).
- Wavelengths: 0.58756, 0.65627, 0.48613, 0.43584 um. The main one is 0.58756 um.
- Image: surface 15, plane.

| position | focal length | F-number | half field (deg) | d2 | d7 | d8 | d10 |
|---|---|---|---|---|---|---|---|
| 1 | 4.83 | 2.8 | 35.1 | 1.00000 | 11.82334 | 6.39368 | 4.93186 |
| 2 | 8.29 | 3.0 | 21.25 | 7.38243 | 5.44086 | 4.48772 | 6.83784 |
| 3 | 14.38 | 3.9 | 12.4 | 10.82331 | 2.0000 | 1.00000 | 10.32555 |

The spaces d change with the zoom. Their numbers are those of the rows in the table below.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 26.2532 | 2.6000 | 1.77250 / 49.60 |  |
| 2 | sphere | 76.0387 | d2 | air |  |
| 3 | sphere | 10.9651 | 1.0000 | 1.84666 / 23.78 |  |
| 4 | sphere | 5.1833 | 4.2692 | air |  |
| 5 | sphere | -18.5991 | 1.0000 | 1.48749 / 70.21 |  |
| 6 | sphere | 6.0022 | 2.4000 | 1.84666 / 23.78 |  |
| 7 | sphere | 13.6560 | d7 | air |  |
| 8 | sphere | infinity | d8 | air | stop |
| 9 | sphere | 23.3185 | 15.9260 | gradient 1 |  |
| 10 | sphere | -20.2536 | d10 | air |  |
| 11 | sphere | infinity | 4.2200 | 1.61700 / 62.80 |  |
| 12 | sphere | infinity | 1.0000 | air |  |
| 13 | sphere | infinity | 0.8000 | 1.51633 / 64.15 |  |
| 14 | sphere | infinity | 1.1931 | air |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number. For `gradient` see the next table.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.58756 | 1.75000 | -1.5595e-3 | 3.3947e-6 |
| 1 | 0.65627 | 1.74550 | -1.5698e-3 | 3.3930e-6 |
| 1 | 0.48613 | 1.76050 | -1.5356e-3 | 3.3963e-6 |
| 1 | 0.43584 | 1.76876 | -1.5112e-3 | 3.1693e-6 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1 | focal length | position 1 | 4.83 | mm | 0.019 | printed | head of the table |
| f2 | focal length | position 2 | 8.29 | mm | 0.033 | printed | head of the table |
| f3 | focal length | position 3 | 14.38 | mm | 0.058 | printed | head of the table |
| bf1 | paraxial focus from the last surface with glass | position 1 | 1.1931 | mm | 0.019 | printed | last distance of the table |
| bf2 | paraxial focus from the last surface with glass | position 2 | 1.1931 | mm | 0.019 | printed | last distance of the table |
| bf3 | paraxial focus from the last surface with glass | position 3 | 1.1931 | mm | 0.019 | printed | last distance of the table |

## Printed but not compared

- Plots of the aberrations: see the PDF.
- The numbers 1/V1, v_eFC and so on behind the gradient tables, which rate the color correction. See
  [text.md](../text.md).

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are at most 0.006 mm RMS. In position 1 no light gets through at the printed
  edge of the field, 35.1 deg; at 0.7 of it everything is sharp.
