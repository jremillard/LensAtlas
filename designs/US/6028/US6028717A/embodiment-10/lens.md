# Zoom lens, 6 elements, 3.3 to 33 mm, f/4.1

- lens: US6028717A/embodiment-10
- source: US6028717A
- example: TABLE 10 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.3 to 33
- f_number: 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 5
aspheric surfaces. The focal length is 3.3 to 33 mm at f/4.1. The table gives 3 positions.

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
| 1 | 3.3 | 4.1 | 1.174 | 6.933 | 2.5 | 1.870005 |
| 2 | 10.4 | not given | 8.011 | 2.503 | 6.93 | 1.865203 |
| 3 | 33 | not given | 17.101 | 0.501 | 8.932 | 1.860931 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.544 | 0.6 | 1.80741 / 31.59 | element 1 |
| 2 | 8.856 | 3.2 | 1.63854 / 55.62 | element 2 |
| 3 | 255.17 | d3 | air |  |
| 4 | -11.63 | 0.5 | 1.7725 / 49.77 | element 3, asphere |
| 5 | 2.135 | 1.327 | air | asphere |
| 6 | 5.037 | 1.2 | 1.7985 / 22.6 | element 4 |
| 7 | 13.642 | d7 | air |  |
| 8 | infinity | 0.4 | air | stop |
| 9 | 2.063 | 1.761 | 1.48749 / 70.44 | element 5, asphere |
| 10 | -4.393 | 0.2 | air |  |
| 11 | -4.18 | 0.655 | 1.80741 / 31.59 | element 6, asphere |
| 12 | 89.289 | d12 | air | asphere |
| 13 | infinity | 4 | 1.5168 / 64.2 | filter and cover glass |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 7.0975E-03 | -3.3106E-03 | 9.0948E-04 | -9.1009E-05 | 1.5581E-06 |
| 5 | 0 | -5.0268E-03 | -2.2635E-03 | -2.049E-03 | 1.2188E-03 | -2.0492E-04 |
| 9 | 0 | -6.7922E-03 | 4.376E-03 | -4.7283E-03 | 1.7022E-03 | -2.8605E-04 |
| 11 | 0 | 8.9966E-03 | 9.6879E-04 | 2.815E-04 | -6.0519E-04 | 2.7835E-04 |
| 12 | 0 | 2.3388E-02 | 1.2923E-02 | -9.0422E-03 | 4.8878E-03 | -3.9886E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.3 | mm | 0.0132 | printed | TABLE 10 in text.md |
| f_2 | focal length | position 2 | 10.4 | mm | 0.0416 | printed | TABLE 10 in text.md |
| f_3 | focal length | position 3 | 33 | mm | 0.132 | printed | TABLE 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The minus signs of the radii of surfaces 4, 10 and 11 are missing in the text of the patent. They
  were found by trying all combinations of signs: only this one gives the printed focal lengths at
  all three positions and leaves the picture in the same place (within 0.012 mm) while zooming.
- One F-number is printed, 4.1. It is taken for the first position.
- The table was read by an AI from the text of the patent and traced before it was taken.
