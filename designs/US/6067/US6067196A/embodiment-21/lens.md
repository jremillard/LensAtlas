# Zoom lens, 3 elements, 36 to 68 mm, f/6.15 to 11.61

- lens: US6067196A/embodiment-21
- source: US6067196A
- example: TABLE 24 (Embodiment 21) in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 6.15 to 11.61
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 3 elements and 4
aspheric surfaces. The focal length is 36 to 68 mm at f/6.15 to 11.61. The table gives 3 positions.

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
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus,
  with the diffractive surfaces included.

| position | focal length | F-number | d3 | d7 |
|---|---|---|---|---|
| 1 | 36 | 6.15 | 14.208 | 10.509 |
| 2 | 46 | 7.85 | 8.568 | 23.019 |
| 3 | 68 | 11.61 | 2 | 50.537 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.803 | 5.725 | 1.493 / 58.34 | element 1, asphere |
| 2 | -9.131 | 2 | air | asphere, diffractive |
| 3 | infinity | d3 | air | stop |
| 4 | -30 | 3.152 | 1.5834 / 30.23 | element 2, asphere |
| 5 | -15.877 | 3.5 | air | asphere, diffractive |
| 6 | -10.551 | 1 | 1.5834 / 30.23 | element 3 |
| 7 | -59.237 | d7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.9558E-04 | 4.0604E-05 | -1.25117E-05 | 1.92444E-06 | -1.40597E-07 | 3.85081E-09 | 0 |
| 2 | 0 | -2.18116E-04 | 1.65267E-05 | -1.04547E-06 | 2.61682E-08 | 0 | 0 | 0 |
| 4 | 0 | 9.41188E-06 | 4.18634E-06 | -1.04362E-07 | 2.42448E-09 | -3.089E-11 | 1.94111E-13 | -4.70429E-16 |
| 5 | 0 | 1.4744E-05 | 7.35909E-08 | 2.65375E-08 | -1.53544E-10 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | -0.00154115 | 3.22548E-06 | -6.40151E-07 | 2.96073E-08 |
| 5 | 0.00166105 | -8.14228E-06 | -1.47822E-08 | 8.74974E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | TABLE 24 (Embodiment 21) in text.md |
| f_2 | focal length | position 2 | 46 | mm | 0.184 | printed | TABLE 24 (Embodiment 21) in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | TABLE 24 (Embodiment 21) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 2 is printed as -9.113. Used here: -9.131 (two digits swapped), which gives all three focal
  lengths within 0.02 %; with the printed number they are 0.7 to 1 % too short.
- The table was read by an AI from the text of the patent and traced before it was taken.
