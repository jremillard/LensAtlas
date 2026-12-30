# Zoom projection lens, 11 elements, 16.11 to 19.34 mm, f/1.58 to 1.68

- lens: US7706079B2/example-1
- source: US7706079B2
- example: Table 1 in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 16.11 to 19.34
- f_number: 1.58 to 1.68
- half_field_deg: 36.9 to 31.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 11 elements and 3 aspheric surfaces. The focal length is 16.11 to 19.34 mm at f/1.58 to 1.68,
with a half field of 36.9 degrees at the wide end. The last block of glass stands for the prism and
the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d12 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.11 | 1.58 | 36.9 | 8.74 | 10 | 17.67 | 0.67 | -0.185437 |
| 2 | 19.34 | 1.68 | 31.7 | 7.11 | 0.79 | 21.96 | 7.2 | -0.2632607 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.202 | 1.8 | 1.8061 / 33.3 | element 1 |
| 2 | 21.915 | 0.2 | 1.52771 / 41.8 | thin plastic layer |
| 3 | 18.77 | 11.37 | air | asphere |
| 4 | -82.1 | 1.6 | 1.60311 / 60.6 | element 2 |
| 5 | 43.632 | d5 | air |  |
| 6 | infinity | 2.66 | 1.84666 / 23.8 | element 3 |
| 7 | -109.769 | 0.83 | air |  |
| 8 | 44.807 | 4 | 1.8061 / 33.3 | element 4 |
| 9 | 257.259 | d9 | air |  |
| 10 | 47.963 | 4.94 | 1.7725 / 49.6 | element 5 |
| 11 | -80.747 | 1.3 | 1.84666 / 23.8 | element 6 |
| 12 | -260.09 | d12 | air |  |
| 13 | -35.463 | 1.5 | 1.80348 / 40.4 | element 7, asphere |
| 14 | -91.42 | 3.4 | air | asphere |
| 15 | -20.139 | 1.2 | 1.84666 / 23.8 | element 8 |
| 16 | 73.277 | 5.33 | 1.60311 / 60.6 | element 9 |
| 17 | -28.351 | 0.2 | air |  |
| 18 | -419.25 | 7.45 | 1.6516 / 58.4 | element 10 |
| 19 | -21.985 | d19 | air |  |
| 20 | 60.168 | 5.88 | 1.713 / 53.9 | element 11 |
| 21 | -86.518 | 7.4 | air |  |
| 22 | infinity | 29.5 | 1.5168 / 64.2 | glass block or cover glass |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 9.4476662E-05 | -3.3718444E-05 | 1.7265749E-06 | -7.9742186E-08 | -3.0651678E-09 | 9.9463611E-11 | 1.0002179E-11 | 9.5003936E-14 | -3.7425556E-14 | -2.9784496E-15 | -5.0519018E-17 | 1.1148368E-17 | 1.0482055E-18 | -6.322387E-20 |
| 13 | 0 | -8.8916749E-06 | 2.0211876E-04 | -4.0270038E-06 | -8.7660625E-07 | -5.3265939E-08 | 1.8955312E-10 | 1.9909609E-10 | 3.9322732E-11 | 3.4561543E-12 | 2.7767448E-14 | -3.6674209E-14 | -6.3815813E-15 | -3.9620487E-16 | 9.2752815E-17 |
| 14 | 0 | 0 | 2.1914439E-04 | 0 | -1.2581507E-06 | -2.7649056E-08 | 1.8048479E-09 | 2.5992753E-10 | 1.421355E-11 | 4.9198274E-14 | -1.2853149E-13 | -1.3847118E-14 | -7.273653E-16 | 3.773831E-17 | 1.5878413E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.11 | mm | 0.0644 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 19.34 | mm | 0.0774 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a back focus of 26.82 mm at the wide end, in air. It agrees with an object about
  1.4 m away; at that distance the image is at the last surface.
- K is 0 for a sphere, as in the usual formula.
- Surface 13 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
