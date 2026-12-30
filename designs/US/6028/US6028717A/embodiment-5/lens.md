# Zoom lens, 6 elements, 3.3 to 26.4 mm, f/4.1 to 5.7

- lens: US6028717A/embodiment-5
- source: US6028717A
- example: TABLE 5 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.3 to 26.4
- f_number: 4.1 to 5.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 5
aspheric surfaces. The focal length is 3.3 to 26.4 mm at f/4.1 to 5.7. The table gives 3 positions.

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
| 1 | 3.3 | 4.1 | 1.174 | 8.298 | 1 | 2.973339 |
| 2 | 9.3 | 5.3 | 8.043 | 3.306 | 3.698 | 2.971118 |
| 3 | 26.4 | 5.7 | 15.461 | 0.501 | 5.51 | 2.913688 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.691 | 0.6 | 1.80741 / 31.59 | element 1 |
| 2 | 7.793 | 2.356 | 1.72 / 50.31 | element 2 |
| 3 | 139.225 | d3 | air |  |
| 4 | -26.981 | 0.8 | 1.85 / 40.04 | element 3, asphere |
| 5 | 2.211 | 0.821 | air | asphere |
| 6 | 4.278 | 1.2 | 1.7985 / 22.6 | element 4 |
| 7 | 18.204 | d7 | air |  |
| 8 | infinity | 0.4 | air | stop |
| 9 | 1.906 | 1.507 | 1.48749 / 70.44 | element 5, asphere |
| 10 | -5.709 | 0.1 | air |  |
| 11 | -6.666 | 0.434 | 1.80741 / 31.59 | element 6, asphere |
| 12 | 10.675 | d12 | air | asphere |
| 13 | infinity | 4 | 1.5168 / 64.2 | filter and cover glass |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | -5.8808E-04 | -7.4948E-05 | 5.3484E-05 | -1.0135E-05 | 7.9335E-07 |
| 5 | 0 | -1.0663E-02 | -2.4982E-04 | -7.275E-04 | 1.7883E-04 | -3.3604E-05 |
| 9 | 0 | -4.555E-03 | 3.9537E-03 | -5.0067E-03 | 2.4452E-03 | -4.8225E-04 |
| 11 | 0 | 1.4594E-02 | -6.65E-04 | -2.8663E-03 | 8.9083E-04 | -1.8308E-04 |
| 12 | 0 | 3.8047E-02 | 9.0521E-03 | -3.3435E-03 | 1.6028E-03 | 5.2665E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.3 | mm | 0.0132 | printed | TABLE 5 in text.md |
| f_2 | focal length | position 2 | 9.3 | mm | 0.0372 | printed | TABLE 5 in text.md |
| f_3 | focal length | position 3 | 26.4 | mm | 0.106 | printed | TABLE 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The minus signs of the radii of surfaces 4, 10 and 11 are missing in the text of the patent. They
  were found by trying all combinations of signs: only this one gives the printed focal lengths at
  all three positions and leaves the picture in the same place (within 0.06 mm) while zooming.
- Signs or powers of ten of some aspheric terms are misprinted: A10 of surface 4: printed -1.0135,
  used -1.0135e-05; A12 of surface 5: printed -3.3604, used -3.3604e-05; A8 of surface 5: printed
  0.0007275, used -0.0007275. With them the light on the axis comes together at all positions, and
  the shape of the surfaces agrees with the numbers that the patent prints for its conditions at ten
  heights of each surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
