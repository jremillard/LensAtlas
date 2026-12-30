# Zoom lens, 3 elements, 36 to 68 mm, f/5.85 to 11.04

- lens: US6067196A/embodiment-13
- source: US6067196A
- example: TABLE 15 (Embodiment 13) in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 5.85 to 11.04
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 3 elements and 4
aspheric surfaces. The focal length is 36 to 68 mm at f/5.85 to 11.04. The table gives 3 positions.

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
| 1 | 36 | 5.85 | 20.246 | 8.078 |
| 2 | 46 | 7.47 | 15.972 | 17.841 |
| 3 | 68 | 11.04 | 11 | 39.281 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.654 | 1.7 | 1.5834 / 30.23 | element 1, asphere |
| 2 | 11.158 | 6.8 | air | asphere, diffractive |
| 3 | 27.642 | 4.5 | 1.48749 / 70.44 | element 2 |
| 4 | -15.451 | 1.53 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -11.119 | 1 | 1.493 / 58.34 | element 3, asphere |
| 7 | -80.645 | d7 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.07167E-04 | 5.94882E-06 | -1.77015E-07 | 1.47358E-09 | 2.42637E-11 | -3.34003E-13 |
| 2 | 0 | -5.37417E-04 | 6.37132E-06 | -2.31016E-07 | 3.40251E-09 | 0 | 0 |
| 6 | 0 | 3.579E-04 | -1.46737E-05 | 4.93788E-07 | -1.07105E-08 | 1.18188E-10 | -4.95732E-13 |
| 7 | 0 | 1.8855E-04 | -3.71495E-06 | 3.53529E-08 | -1.9505E-10 | 6.55611E-13 | -1.15257E-15 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | -0.000275811 | -3.38384E-07 | 3.6496E-07 | -1.19618E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | TABLE 15 (Embodiment 13) in text.md |
| f_2 | focal length | position 2 | 46 | mm | 0.184 | printed | TABLE 15 (Embodiment 13) in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | TABLE 15 (Embodiment 13) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
