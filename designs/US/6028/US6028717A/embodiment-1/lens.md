# Zoom lens, 6 elements, 3.4 to 19.3 mm, f/4.1 to 5.8

- lens: US6028717A/embodiment-1
- source: US6028717A
- example: TABLE 1 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.4 to 19.3
- f_number: 4.1 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 4
aspheric surfaces. The focal length is 3.4 to 19.3 mm at f/4.1 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d9 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 3.4 | 4.1 | 0.8 | 6.461 | 2.397 | 1.084 | 2.497698 |
| 2 | 8 | 4.9 | 4.864 | 3.604 | 1.437 | 2.933 | 2.492364 |
| 3 | 19.3 | 5.8 | 8.554 | 0.9 | 1.3 | 4.184 | 2.492275 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.242 | 0.55 | 1.8335 / 21 | element 1 |
| 2 | 7.03 | 0.275 | air |  |
| 3 | 7.438 | 1.839 | 1.7725 / 49.77 | element 2 |
| 4 | 65.016 | d4 | air |  |
| 5 | -61.856 | 0.6 | 1.7725 / 49.77 | element 3 |
| 6 | 2.127 | 1.175 | air |  |
| 7 | -46.311 | 0.878 | 1.8335 / 21 | element 4, asphere |
| 8 | -10.482 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 2.115 | 1.538 | 1.48749 / 70.44 | element 5 |
| 11 | -106.252 | 0.801 | air |  |
| 12 | -36.258 | 0.5 | 1.8335 / 21 | element 6, asphere |
| 13 | 9.906 | d13 | air | asphere |
| 14 | infinity | 4.2 | 1.5168 / 64.2 | filter and cover glass |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -1.3551E-03 | 4.4693E-03 | -5.0477E-03 | 2.3757E-03 | -3.4931E-04 |
| 8 | 0 | -6.4755E-03 | 3.5527E-03 | -4.1239E-03 | 1.8282E-03 | -2.6989E-04 |
| 12 | 0 | -5.3322E-02 | 4.1161E-03 | -8.4613E-03 | 4.7749E-03 | -1.0144E-03 |
| 13 | 0 | -3.4433E-02 | 1.0406E-02 | -7.3665E-03 | 5.1159E-03 | -9.5123E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.4 | mm | 0.0136 | printed | TABLE 1 in text.md |
| f_2 | focal length | position 2 | 8 | mm | 0.032 | printed | TABLE 1 in text.md |
| f_3 | focal length | position 3 | 19.3 | mm | 0.0772 | printed | TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The minus signs of the radii of surfaces 5 and 7 are missing in the text of the patent. They were
  found by trying all combinations of signs: only this one gives the printed focal lengths at all
  three positions and leaves the picture in the same place (within 0.012 mm) while zooming.
- Signs or powers of ten of some aspheric terms are misprinted: A10 of surface 7: printed
  0.00023757, used 0.0023757. With them the light on the axis comes together at all positions, and
  the shape of the surfaces agrees with the numbers that the patent prints for its conditions at ten
  heights of each surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
