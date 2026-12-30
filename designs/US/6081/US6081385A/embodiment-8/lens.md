# Zoom lens, 6 elements, 22.55 to 85.5 mm, f/5.7 to 10

- lens: US6081385A/embodiment-8
- source: US6081385A
- example: TABLE 8 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.55 to 85.5
- f_number: 5.7 to 10
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a lens shutter camera, by Minolta Co., Ltd. from the patent "Optical system design
and production method". It has 6 elements and 7 aspheric surfaces. The focal length is 22.55 to 85.5
mm at f/5.7 to 10. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 22.55 | 5.7 | 2.3 | 9.766 | 5.201732 |
| 2 | 41 | 8 | 6.509 | 4.567 | 22.16783 |
| 3 | 85.5 | 10 | 13.187 | 0.9 | 58.62077 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34.707 | 0.698 | 1.7985 / 22.6 | element 1 |
| 2 | -48.01 | 0.1 | air |  |
| 3 | 11.652 | 1.598 | 1.48749 / 70.44 | element 2, asphere |
| 4 | 21.202 | d4 | air | asphere |
| 5 | -23.909 | 1.3 | 1.54814 / 45.82 | element 3, asphere |
| 6 | -31.355 | 1 | air | asphere |
| 7 | infinity | 1.59 | air | stop |
| 8 | -16.914 | 3.11 | 1.48749 / 70.44 | element 4 |
| 9 | -5.836 | d9 | air | asphere |
| 10 | -7.988 | 1.75 | 1.48749 / 70.44 | element 5, asphere |
| 11 | -7.924 | 0.938 | air | asphere |
| 12 | -8.595 | 0.65 | 1.58313 / 59.46 | element 6 |
| 13 | -83.087 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.4711401E-04 | 1.6477938E-05 | -1.1836071E-06 | 9.4016093E-08 | -4.8532319E-09 | 1.3326931E-10 | -1.4371726E-12 |
| 4 | 0 | -1.6970229E-04 | 1.1526026E-05 | 6.8195112E-07 | -1.118407E-07 | 6.4807651E-09 | -1.8229382E-10 | 2.1235723E-12 |
| 5 | 0 | 7.6229639E-04 | 5.2030073E-05 | -8.0023801E-06 | 1.2270021E-06 | -1.1221755E-07 | 5.23761E-09 | -9.8264545E-11 |
| 6 | 0 | 1.4751246E-03 | 1.11694E-04 | -1.2075263E-05 | 5.4081907E-07 | 1.4870778E-07 | -1.9029104E-08 | 6.7678056E-10 |
| 9 | 0 | 1.1906452E-04 | 3.8827966E-06 | -5.27202E-07 | 3.3061693E-08 | -1.4803086E-09 | 0 | 0 |
| 10 | 0 | 7.610548E-04 | 1.1344512E-05 | -7.2820495E-07 | 1.4320216E-08 | -1.4215364E-10 | 2.2707569E-12 | -2.1645474E-14 |
| 11 | 0 | 5.2908451E-04 | 1.9071231E-06 | -3.2979307E-07 | 2.5443243E-08 | -9.7012324E-10 | 1.619683E-11 | -9.4293353E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.55 | mm | 0.0902 | printed | TABLE 8 in text.md |
| f_2 | focal length | position 2 | 41 | mm | 0.164 | printed | TABLE 8 in text.md |
| f_3 | focal length | position 3 | 85.5 | mm | 0.342 | printed | TABLE 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent has lost the minus signs of the exponents of the aspheric terms ("x 10^7"
  instead of 10^-7). With minus signs the light on the axis comes together at all three positions.
- The heading of the aspheric terms of surface 9 says "9th surface (r2)"; the table marks r9 as
  aspheric.
- The table was read by an AI from the text of the patent and traced before it was taken.
