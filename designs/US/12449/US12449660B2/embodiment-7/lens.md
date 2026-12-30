# Headset eyepiece, 4 elements, 25.4 to 23.94 mm

- lens: US12449660B2/embodiment-7
- source: US12449660B2
- example: Embodiment 7, in text.md
- type: headset eyepiece
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 25.4 to 23.94
- f_number: not given
- half_field_deg: 44.9 to 49.7
- wavelength_um: 0.555
- reading: AI

## Description

A headset eyepiece from the patent "Optical lens assembly and head-mounted electronic device". It
has 4 elements and eight aspheric surfaces and three conic surfaces. The focal length is 25.4 to
23.94 mm, with a half field of 44.9 to 49.7 degrees. The light is reflected twice between a half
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
- Image: surface 21, plane.

| position | d3 | d19 | focal length | half field (deg) |
|---|---|---|---|---|
| 1 | 4.884 | 1.37 | 25.4 | 44.9 |
| 2 | 0.1 | 6.154 | 23.94 | 49.7 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 12 | air | pupil of the eye, stop |
| 2 | even asphere | 72.48 | 6.083 | 1.545 / 57 | element 1 |
| 3 | even asphere | -73.832 | d3 | air |  |
| 4 | even asphere | -181.175 | 2 | 1.657 / 20.9 | element 2 |
| 5 | sphere | infinity | 0 | air |  |
| 6 | sphere | infinity | 0.1 | 1.533 / 56 | absorptive polarizer |
| 7 | sphere | infinity | 0.1 | 1.533 / 56 | reflective polarizer |
| 8 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder |
| 9 | sphere | infinity | 1.825 | 1.657 / 20.9 | element 3 |
| 10 | even asphere | 194.941 | 9.533 | 1.545 / 57 | element 4 |
| 11 | even asphere | -89.819 | -9.533 | mirror | half mirror |
| 12 | even asphere | 194.941 | -1.825 | 1.657 / 20.9 | element 3, passed again |
| 13 | sphere | infinity | -0.1 | 1.533 / 56 | phase retarder, passed again |
| 14 | sphere | infinity | -0.1 | 1.533 / 56 | reflective polarizer, passed again |
| 15 | sphere | infinity | 0.1 | mirror | reflective polarizer, used as a mirror |
| 16 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder, passed again |
| 17 | sphere | infinity | 1.825 | 1.657 / 20.9 | element 3, passed again |
| 18 | even asphere | 194.941 | 9.533 | 1.545 / 57 | element 4, passed again |
| 19 | even asphere | -89.819 | d19 | air |  |
| 20 | sphere | infinity | 0.1 | 1.533 / 56 | phase |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.923E-05 | 2.0283E-07 | -6.6271E-10 | -2.4062E-12 | 2.7147E-14 | -8.3399E-17 | 7.7536E-20 |
| 3 | 0 | -2.5948E-05 | 8.6459E-08 | -7.3762E-12 | -2.613E-14 | -8.6235E-15 | 4.6143E-17 | -7.7351E-20 |
| 4 | 0 | 8.2913E-06 | 4.1865E-10 | 6.3604E-12 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | 52.222 | 1.6258E-05 | -1.3258E-07 | 8.414E-10 | -3.3251E-12 | 7.6933E-15 | -9.3893E-18 | 4.6671E-21 |
| 11 | -13.984 | -1.1942E-06 | 7.3026E-09 | -3.8825E-11 | 1.1984E-13 | -1.9609E-16 | 1.5024E-19 | -2.8697E-23 |
| 12 | 52.222 | 1.6258E-05 | -1.3258E-07 | 8.414E-10 | -3.3251E-12 | 7.6933E-15 | -9.3893E-18 | 4.6671E-21 |
| 18 | 52.222 | 1.6258E-05 | -1.3258E-07 | 8.414E-10 | -3.3251E-12 | 7.6933E-15 | -9.3893E-18 | 4.6671E-21 |
| 19 | -13.984 | -1.1942E-06 | 7.3026E-09 | -3.8825E-11 | 1.1984E-13 | -1.9609E-16 | 1.5024E-19 | -2.8697E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.4 | mm | 0.09 | printed | Table 25 in text.md |
| f_2 | focal length | position 2 | 23.94 | mm | 0.09 | printed | Table 25 in text.md |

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
