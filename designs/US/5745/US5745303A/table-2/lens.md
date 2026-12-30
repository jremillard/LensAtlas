# Zoom lens, 2 elements, 26 to 35.01 mm, f/9.6 to 11.3

- lens: US5745303A/table-2
- source: US5745303A
- example: Table II in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 26 to 35.01
- f_number: 9.6 to 11.3
- half_field_deg: 39.75 to 31.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens system". It has 2 elements
and 2 aspheric surfaces. The focal length is 26 to 35.01 mm at f/9.6 to 11.3, with a half field of
39.75 to 31.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image: a sphere with the radius -100, its vertex at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d4 |
|---|---|---|---|---|---|
| 1 | 26 | 9.6 | 39.75 | 6.211 | 24.04 |
| 2 | 30.17 | 10.4 | 35.65 | 3.679 | 26.22 |
| 3 | 35.01 | 11.3 | 31.7 | 1.5 | 28.75 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.364 | 1.5 | 1.5384 / 40.3 | element 1 |
| 2 | 12.984 | d2 | air |  |
| 3 | 5.821 | 6.007 | 1.49116 / 57.6 | element 2, asphere |
| 4 | 15.401 | d4 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.20275 | -3.1115E-04 | 5.5017E-05 | -3.5607E-06 | 9.1256E-08 |
| 4 | -30.2003 | 4.1239E-04 | 7.0861E-04 | -1.0263E-04 | -1.0628E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26 | mm | 0.104 | printed | Table II in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 24.04 | mm | 0.156 | printed | Table II in text.md |
| f_2 | focal length | position 2 | 30.17 | mm | 0.121 | printed | Table II in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 26.22 | mm | 0.18102 | printed | Table II in text.md |
| f_3 | focal length | position 3 | 35.01 | mm | 0.14 | printed | Table II in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 28.75 | mm | 0.21006 | printed | Table II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: radius 3 is printed 3.821 and taken as 5.821. The printed curvature 0.17179 is
  its reciprocal, and the focal length of the lens is then 15.79 as printed.
- The film is curved: the text gives the image surface a radius of 100 mm. With the center of
  curvature on the side of the lens the light at 0.9 of the field of the wide-angle end is spread
  over 0.04 mm instead of 0.17 mm on a flat film, and the picture reaches 21 to 21.5 mm at all
  positions, the half diagonal of the printed frame (43.267 mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
