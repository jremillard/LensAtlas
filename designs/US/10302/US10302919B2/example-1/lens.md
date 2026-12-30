# Wide angle lens for cameras without mirror, 15.5 mm, f/2.06, 110 degrees

- lens: US10302919B2/example-1
- source: US10302919B2
- example: Example 1 in text.md
- type: camera lens, wide angle
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 15.5
- f_number: 2.06
- half_field_deg: 54.7
- wavelength_um: 0.5876
- reading: AI

## Description

Very wide lens with a large aperture for cameras without a mirror. By ANHUI CHANGGENG OPTICS
TECHNOLOGY CO., LTD., from the patent "Mirrorless large-aperture ultra wide-angle lens". The first
group stands still and the second one moves for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d12 | d23 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 15.5 | infinity | 2.06 | 54.7 | 3.448 | 15.6837 | 1 |
| 2 | 15.495 | 762.8 | 2.06 | 54.7 | 3.15 | 15.9816 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.7777 | 1.8 | 1.72916 / 54.67 | element 1 |
| 2 | 18.7557 | 5.6312 | air |  |
| 3 | 25 | 2 | 1.8061 / 40.73 | element 2, asphere |
| 4 | 12.8006 | 3.4629 | air | asphere |
| 5 | 35.2429 | 1.5 | 1.80518 / 25.46 | element 3 |
| 6 | 18.4938 | 3.6876 | air |  |
| 7 | 49.4811 | 10 | 1.91082 / 35.25 | element 4 |
| 8 | -49.4811 | 1.5 | air |  |
| 9 | -34.1159 | 2 | 1.497 / 81.61 | element 5 |
| 10 | 16.8442 | 0 | air |  |
| 11 | 16.8442 | 7.5 | 1.62004 / 36.3 | element 6 |
| 12 | -36.4636 | d12 | air |  |
| 13 | infinity | 2.4344 | air | stop |
| 14 | -64.3212 | 2 | 1.8061 / 33.27 | element 7 |
| 15 | 64.3212 | 1 | air |  |
| 16 | 18.1302 | 1.5 | 1.90366 / 31.31 | element 8 |
| 17 | 12.4289 | 9.9 | 1.497 / 81.61 | element 9 |
| 18 | -12.4289 | 1.5 | 1.83481 / 42.72 | element 10 |
| 19 | -26.3138 | 0.15 | air |  |
| 20 | 30.3336 | 7 | 1.497 / 81.61 | element 11 |
| 21 | -24.3462 | 10.5287 | air |  |
| 22 | -14.0614 | 1.8 | 1.58313 / 59.46 | element 12, asphere |
| 23 | -20 | d23 | air | asphere |
| 24 | infinity | 2 | 1.5168 / 64.2 | cover glass |
| 25 | infinity | d25 | air | cover glass, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -1.3707 | -1.17922E-05 | -2.42926E-08 | 1.19122E-10 | -4.63418E-13 | 4.68088E-16 |
| 4 | -0.7465 | -2.62577E-05 | -1.64819E-07 | 4.27783E-10 | -2.38377E-12 | 4.58404E-15 |
| 22 | 0.1397 | 2.80111E-05 | 1.12817E-06 | -9.53129E-09 | 2.83332E-11 | 0 |
| 23 | -7.2261 | -3.98955E-05 | 1.56517E-06 | -1.18499E-08 | 4.20888E-11 | -6.3552E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.5 | mm | 0.02 | printed | Example 1 in text.md |
| image_1 | paraxial image from the last surface | position 1 | 1 | mm | 0.05 | printed | Example 1 in text.md |
| image_2 | paraxial image from the last surface | position 2 | 1 | mm | 0.06 | printed | Example 1 in text.md |
| ratio | focal length of the first group divided by that of the second | position 1 | 6.469 |  | 0.01 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed formula has 1 + K under the root, but the numbers printed as K are 1 + K themselves: K
  here is the printed number minus 1. Only for surface 3 the printed -1.3707 is K itself.
- Two corrections, found by tracing over the field: A6 of surface 22 is printed as 1.12817e-007 and
  taken as 1.12817e-006, and K of surface 3 as said. Beams at 0, 12, 24, 36 and 46 degrees with half
  of the aperture then meet within 0.001 to 0.005 mm. As printed they are blurred by 0.1 mm on the
  axis and more than 1 mm at 24 degrees.
- The object distance of position 2 is not printed. 762.8 gives the printed magnification of 0.02,
  and the image then falls 1.04 behind the last surface (printed 1.00).
- Towards the edge of the field the lens rims cut off part of the beam. The patent does not print
  their diameters.
- The table was read by an AI from the text of the patent and traced before it was taken.
