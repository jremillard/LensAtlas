# Zoom lens, 4 elements, 25.8 to 73.1 mm, f/3.41 to 9.67

- lens: US6067196A/embodiment-8
- source: US6067196A
- example: TABLE 9 (Embodiment 8) in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.8 to 73.1
- f_number: 3.41 to 9.67
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 4 elements and 4
aspheric surfaces. The focal length is 25.8 to 73.1 mm at f/3.41 to 9.67. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + ... in mm at the d
  line (587.6 nm), first order, so in radians 2π φ / 0.0005876. At another wavelength λ the path is
  φ λ / 587.6 nm. A negative C2 focuses. The patent calls the coefficients R2, R4 and so on.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus,
  with the diffractive surfaces included.

| position | focal length | F-number | d5 | d9 |
|---|---|---|---|---|
| 1 | 25.8 | 3.41 | 12.077 | 4.997 |
| 2 | 44.3 | 5.86 | 5.896 | 21.961 |
| 3 | 73.1 | 9.67 | 2.5 | 48.361 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.819 | 2.8 | 1.84506 / 23.66 | element 1, asphere |
| 2 | -20.233 | 1.5 | air | asphere |
| 3 | 237.389 | 6.44 | 1.48749 / 70.44 | element 2 |
| 4 | -9.191 | 1.4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -64.24 | 3.35 | 1.5251 / 56.38 | element 3, asphere, diffractive |
| 7 | -22.091 | 3.678 | air | asphere |
| 8 | -9.335 | 1 | 1.78831 / 47.32 | element 4 |
| 9 | -65.677 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.400813 | -1.78107E-04 | 5.50759E-06 | 2.93538E-08 | -2.40715E-09 | 2.23807E-11 | 0 |
| 2 | -8.887327 | 1.60475E-04 | 3.66891E-06 | 1.05499E-07 | -1.42789E-09 | 3.50091E-11 | 0 |
| 6 | -735.249329 | -1.11754E-04 | 3.90159E-06 | -5.18108E-08 | 5.07383E-10 | 0 | 0 |
| 7 | -0.793368 | -4.17901E-05 | -8.29285E-07 | 2.07422E-08 | 4.38087E-10 | -2.12745E-11 | 1.89823E-13 |

| surface | C2 | C4 | C6 | C8 | C10 | C12 |
|---|---|---|---|---|---|---|
| 6 | 0.000153161 | 5.2822E-05 | -2.97302E-06 | 5.72159E-08 | -3.94571E-10 | 4.67051E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.8 | mm | 0.103 | printed | TABLE 9 (Embodiment 8) in text.md |
| f_2 | focal length | position 2 | 44.3 | mm | 0.177 | printed | TABLE 9 (Embodiment 8) in text.md |
| f_3 | focal length | position 3 | 73.1 | mm | 0.292 | printed | TABLE 9 (Embodiment 8) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 6 is printed as 64.240 without a minus sign. With -64.240 all three focal lengths come out
  within 0.05 %, with the printed sign the last one is 28 instead of 73.1.
- The table was read by an AI from the text of the patent and traced before it was taken.
