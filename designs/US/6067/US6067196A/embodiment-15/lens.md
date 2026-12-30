# Zoom lens, 3 elements, 36 to 68 mm, f/5.69 to 10.74

- lens: US6067196A/embodiment-15
- source: US6067196A
- example: TABLE 17 (Embodiment 15) in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 5.69 to 10.74
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 3 elements and 4
aspheric surfaces. The focal length is 36 to 68 mm at f/5.69 to 10.74. The table gives 3 positions.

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

| position | focal length | F-number | d5 | d7 |
|---|---|---|---|---|
| 1 | 36 | 5.69 | 22.486 | 8.075 |
| 2 | 46 | 7.27 | 17.1296 | 19.309 |
| 3 | 68 | 10.74 | 10.889 | 44.031 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.32 | 2.249 | 1.5834 / 30.23 | element 1, asphere |
| 2 | 25.291 | 1.039 | air | asphere |
| 3 | -60.177 | 4.5 | 1.48749 / 70.44 | element 2 |
| 4 | -8.508 | 1.53 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -13.278 | 1 | 1.493 / 58.34 | element 3, asphere, diffractive |
| 7 | -80.645 | d7 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -6.55457E-04 | 1.115E-05 | -9.86513E-07 | 2.90576E-08 | -1.32184E-10 | -6.50647E-12 |
| 2 | 0 | -3.77904E-04 | 1.33495E-05 | -8.22387E-07 | 2.43242E-08 | 0 | 0 |
| 6 | 0 | 2.74942E-04 | -5.31916E-06 | 6.28429E-08 | -2.21283E-10 | 0 | 0 |
| 7 | 0 | 1.6612E-04 | -3.27185E-06 | 3.65853E-08 | -2.15009E-10 | 6.99825E-13 | -1.07237E-15 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 6 | 0.000406319 | 2.22987E-06 | -5.98544E-08 | 3.45163E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | TABLE 17 (Embodiment 15) in text.md |
| f_2 | focal length | position 2 | 46 | mm | 0.184 | printed | TABLE 17 (Embodiment 15) in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | TABLE 17 (Embodiment 15) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
