# Zoom lens, 6 elements, 3.3 to 19.8 mm, f/4.1

- lens: US6028717A/embodiment-8
- source: US6028717A
- example: TABLE 8 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.3 to 19.8
- f_number: 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 5
aspheric surfaces. The focal length is 3.3 to 19.8 mm at f/4.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d3 | d7 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 3.3 | 4.1 | 1.174 | 6.037 | 2 | 1.898271 |
| 2 | 8 | not given | 1.625 | 1.844 | 6.593 | 1.896912 |
| 3 | 19.8 | not given | 9.352 | 0.501 | 8.536 | 1.894137 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.736 | 0.6 | 1.84666 / 23.82 | element 1 |
| 2 | 6.617 | 2.8 | 1.58267 / 46.43 | element 2 |
| 3 | -125.571 | d3 | air |  |
| 4 | -12.032 | 0.5 | 1.8042 / 46.5 | element 3, asphere |
| 5 | 2.051 | 1.05 | air | asphere |
| 6 | 4.57 | 1.2 | 1.7985 / 22.6 | element 4 |
| 7 | 14.472 | d7 | air |  |
| 8 | infinity | 0.4 | air | stop |
| 9 | 2.092 | 1.5 | 1.48749 / 70.44 | element 5, asphere |
| 10 | -6.912 | 0.1 | air |  |
| 11 | -48.525 | 0.68 | 1.84666 / 23.82 | element 6, asphere |
| 12 | 7.438 | d12 | air | asphere |
| 13 | infinity | 4 | 1.5168 / 64.2 | filter and cover glass |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 3.8104E-03 | -1.9863E-03 | 5.8725E-04 | -6.9676E-05 | 2.4236E-06 |
| 5 | 0 | -1.0488E-02 | -1.3654E-03 | -2.0255E-03 | 9.7516E-04 | -1.7463E-04 |
| 9 | 0 | -8.8749E-03 | 2.5363E-03 | -4.3935E-03 | 1.8136E-03 | -3.2438E-04 |
| 11 | 0 | 1.4049E-02 | 1.5318E-03 | -1.6627E-04 | -6.8691E-04 | 3.0468E-04 |
| 12 | 0 | 3.0477E-02 | 1.1214E-02 | -6.7234E-03 | 4.0279E-03 | -3.9886E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.3 | mm | 0.0132 | printed | TABLE 8 in text.md |
| f_2 | focal length | position 2 | 8 | mm | 0.032 | printed | TABLE 8 in text.md |
| f_3 | focal length | position 3 | 19.8 | mm | 0.0792 | printed | TABLE 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The minus signs of the radii of surfaces 3, 4, 10 and 11 are missing in the text of the patent.
  They were found by trying all combinations of signs: only this one gives the printed focal lengths
  at all three positions and leaves the picture in the same place (within 0.012 mm) while zooming.
- Signs or powers of ten of some aspheric terms are misprinted: A6 of surface 5: printed 0.0013654,
  used -0.0013654; A8 of surface 5: printed 0.0020255, used -0.0020255; A12 of surface 12: printed
  0.00039886, used -0.00039886. With them the light on the axis comes together at all positions, and
  the shape of the surfaces agrees with the numbers that the patent prints for its conditions at ten
  heights of each surface.
- One F-number is printed, 4.1. It is taken for the first position.
- The table was read by an AI from the text of the patent and traced before it was taken.
