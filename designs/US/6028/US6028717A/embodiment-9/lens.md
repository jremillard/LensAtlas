# Zoom lens, 6 elements, 3.3 to 26.4 mm, f/4.1 to 5.73

- lens: US6028717A/embodiment-9
- source: US6028717A
- example: TABLE 9 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.3 to 26.4
- f_number: 4.1 to 5.73
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 5
aspheric surfaces. The focal length is 3.3 to 26.4 mm at f/4.1 to 5.73. The table gives 3 positions.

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
| 1 | 3.3 | 4.1 | 1.173 | 6.132 | 2.2 | 1.874759 |
| 2 | 9.3 | 5.25 | 5.4 | 2.254 | 6.278 | 1.877927 |
| 3 | 26.4 | 5.73 | 12.287 | 0.501 | 9.031 | 1.885414 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.643 | 0.6 | 1.84666 / 23.82 | element 1 |
| 2 | 7.356 | 2.4 | 1.70154 / 41.15 | element 2 |
| 3 | 100.461 | d3 | air |  |
| 4 | -20.857 | 0.5 | 1.7545 / 51.57 | element 3, asphere |
| 5 | 2.062 | 1.34 | air | asphere |
| 6 | 3.947 | 1.2 | 1.7985 / 22.6 | element 4 |
| 7 | 6.089 | d7 | air |  |
| 8 | infinity | 0.4 | air | stop |
| 9 | 2.02 | 1.6 | 1.48749 / 70.44 | element 5, asphere |
| 10 | -10.684 | 0.1 | air |  |
| 11 | -32.168 | 0.63 | 1.84666 / 23.82 | element 6, asphere |
| 12 | 9.493 | d12 | air | asphere |
| 13 | infinity | 4 | 1.5168 / 64.2 | filter and cover glass |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 4.9606E-03 | -1.8679E-03 | 1.8135E-04 | 2.5065E-05 | -3.4002E-06 |
| 5 | 0 | -5.3884E-03 | -1.2523E-03 | -1.6825E-03 | 2.551E-04 | 1.2877E-05 |
| 9 | 0 | -7.409E-03 | 3.6776E-03 | -4.5738E-03 | 1.7594E-03 | -2.8578E-04 |
| 11 | 0 | 1.2523E-02 | 6.5982E-04 | -5.7961E-04 | -2.4606E-04 | 9.9508E-05 |
| 12 | 0 | 2.9975E-02 | 1.0943E-02 | -5.3112E-03 | 2.2484E-03 | 9.4187E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.3 | mm | 0.0132 | printed | TABLE 9 in text.md |
| f_2 | focal length | position 2 | 9.3 | mm | 0.0372 | printed | TABLE 9 in text.md |
| f_3 | focal length | position 3 | 26.4 | mm | 0.106 | printed | TABLE 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The minus signs of the radii of surfaces 4, 10 and 11 are missing in the text of the patent. They
  were found by trying all combinations of signs: only this one gives the printed focal lengths at
  all three positions and leaves the picture in the same place (within 0.012 mm) while zooming.
- Signs or powers of ten of some aspheric terms are misprinted: A12 of surface 4: printed 3.4002,
  used -3.4002e-06. With them the light on the axis comes together at all positions, and the shape
  of the surfaces agrees with the numbers that the patent prints for its conditions at ten heights
  of each surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
