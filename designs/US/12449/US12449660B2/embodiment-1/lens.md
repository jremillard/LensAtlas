# Headset eyepiece, 3 elements, 25.45 to 24.34 mm

- lens: US12449660B2/embodiment-1
- source: US12449660B2
- example: Embodiment 1, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 25.45 to 24.34
- f_number: not given
- half_field_deg: 45 to 49.75
- wavelength_um: 0.555
- reading: AI

## Description

A headset eyepiece from the patent "Optical lens assembly and head-mounted electronic device". It
has 3 elements and four aspheric surfaces and four conic surfaces. The focal length is 25.45 to
24.34 mm, with a half field of 45 to 49.75 degrees. The light is reflected twice between a half
mirror and a reflective polarizer, so the eyepiece is short. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Index and Abbe number are at the d line (587.6 nm), although the lens is made for the wavelength above.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: 10 mm diameter at the stop.
- Half field: see the table.
- Image: surface 19, plane.

| position | d3 | d17 | focal length | half field (deg) |
|---|---|---|---|---|
| 1 | 4.73 | 1.273 | 25.45 | 45 |
| 2 | 0.3 | 5.703 | 24.34 | 49.75 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 12 | air | pupil of the eye, stop |
| 2 | even asphere | 68.053 | 5.395 | 1.544 / 55.9 | element 1 |
| 3 | even asphere | -148.198 | d3 | air |  |
| 4 | sphere | infinity | 0.1 | 1.533 / 56 | absorptive polarizer |
| 5 | sphere | infinity | 0.1 | 1.533 / 56 | reflective polarizer |
| 6 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder |
| 7 | sphere | infinity | 2.841 | 1.645 / 23.4 | element 2 |
| 8 | sphere | 84.418 | 9.226 | 1.544 / 55.9 | element 3 |
| 9 | even asphere | -89.958 | -9.226 | mirror | half mirror |
| 10 | sphere | 84.418 | -2.841 | 1.645 / 23.4 | element 2, passed again |
| 11 | sphere | infinity | -0.1 | 1.533 / 56 | phase retarder, passed again |
| 12 | sphere | infinity | -0.1 | 1.533 / 56 | reflective polarizer, passed again |
| 13 | sphere | infinity | 0.1 | mirror | reflective polarizer, used as a mirror |
| 14 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder, passed again |
| 15 | sphere | infinity | 2.841 | 1.645 / 23.4 | element 2, passed again |
| 16 | sphere | 84.418 | 9.226 | 1.544 / 55.9 | element 3, passed again |
| 17 | even asphere | -89.958 | d17 | air |  |
| 18 | sphere | infinity | 0.1 | 1.533 / 56 | phase |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 6.4506 | -7.7525E-05 | 1.0226E-06 | -1.0507E-08 | 7.1622E-11 | -2.9981E-13 | 6.9916E-16 | -6.7398E-19 |
| 3 | -24.258 | -8.0096E-05 | 4.7232E-07 | -1.6122E-09 | -3.9444E-12 | 6.6104E-14 | -2.546E-16 | 3.6511E-19 |
| 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | -21.561 | 2.399E-07 | -3.2009E-09 | 3.7419E-13 | 9.4705E-15 | -7.5134E-18 | -2.402E-20 | 2.8501E-23 |
| 17 | -21.561 | 2.399E-07 | -3.2009E-09 | 3.7419E-13 | 9.4705E-15 | -7.5134E-18 | -2.402E-20 | 2.8501E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.45 | mm | 0.09 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 24.34 | mm | 0.09 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display, as the patent prints it. The two mirrors are met at
  the surfaces with the material "mirror"; in front of and behind them the light goes through the
  same faces, which are listed again.
- The focal length is printed for light of 0.555 um. The table has the index for the d line only,
  which makes the focal length about 0.2 % longer.
- Surface 1 here is the row "0 Stop" of the patent, so all numbers are one higher than in the text.
- Position 1 is for a near point, position 2 for a far point. The patent does not print the two
  distances. From the table, the picture on the display is seen at about 0.1 m and at about 1 m, so
  a distant object is imaged behind the display. The field and the focal length are printed for
  both.
- The table was read by an AI from the text of the patent and traced before it was taken.
