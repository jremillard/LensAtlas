# Zoom lens, 7 elements, 36 to 78 mm, f/4.1 to 5.8

- lens: US5257135A/embodiment-8
- source: US5257135A
- example: Embodiment 8 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 78
- f_number: 4.1 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 7
elements and 7 aspheric surfaces. The focal length is 36 to 78 mm at f/4.1 to 5.8. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes the conic as 1 - ε c² r²; here K = ε - 1.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d9 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 36 | 4.1 | 3 | 5.654 | 7 | 45.65344 |
| 2 | 50 | 4.9 | 9.89 | 4.186 | 4 | 53.62277 |
| 3 | 78 | 5.8 | 26.032 | 3 | 1 | 61.30986 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.977 | 1.7 | 1.84666 / 23.83 | element 1 |
| 2 | 51 | 7 | 1.671 / 51.73 | element 2 |
| 3 | 3209.345 | 0.1 | air |  |
| 4 | 31.351 | 4 | 1.7725 / 49.77 | element 3 |
| 5 | 35.4 | d5 | air |  |
| 6 | -2379.422 | 2.5 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 10.357 | 3.992 | air |  |
| 8 | 18.202 | 3 | 1.78472 / 25.75 | element 5, asphere |
| 9 | 33.249 | d9 | air | asphere |
| 10 | infinity | d10 | air | stop |
| 11 | 14.73 | 8 | 1.5168 / 64.2 | element 6, asphere |
| 12 | -18.742 | 1 | air | asphere |
| 13 | 68.896 | 2.868 | 1.84666 / 23.83 | element 7, asphere |
| 14 | 22.178 | d14 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 2.7937E-06 | 0 | 0 | 0 | 0 |
| 8 | 0 | 1.3547E-05 | 9.0872E-08 | 8.194E-12 | -5.0521E-13 | 7.952E-16 |
| 9 | 0 | -1.5157E-05 | -5.9136E-08 | -1.0434E-10 | -1.1108E-12 | -1.9732E-14 |
| 11 | 0 | -2.7335E-05 | -1.3721E-07 | -1.0661E-09 | -1.2969E-11 | -1.0546E-13 |
| 12 | 0 | 3.2152E-05 | 6.6105E-08 | -1.5678E-09 | -3.1317E-11 | -2.7964E-13 |
| 13 | 0 | -4.3836E-05 | -1.8729E-07 | -5.06E-09 | -1.4052E-11 | 7.6948E-14 |
| 14 | 0 | 7.4836E-07 | 5.1282E-09 | 3.8429E-10 | 2.4264E-12 | 1.0234E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two lines of aspheric terms are labeled r12. The first belongs to surface 11, which has none
  otherwise and is marked as aspheric in the table; the light meets seventeen times better so.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.045 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
