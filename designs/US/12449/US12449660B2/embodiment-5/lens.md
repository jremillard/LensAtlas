# Headset eyepiece, 4 elements, 25.68 to 24.47 mm

- lens: US12449660B2/embodiment-5
- source: US12449660B2
- example: Embodiment 5, in text.md
- type: headset eyepiece
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 25.68 to 24.47
- f_number: not given
- half_field_deg: 45.4 to 50
- wavelength_um: 0.555
- reading: AI

## Description

A headset eyepiece from the patent "Optical lens assembly and head-mounted electronic device". It
has 4 elements and seven aspheric surfaces and four conic surfaces. The focal length is 25.68 to
24.47 mm, with a half field of 45.4 to 50 degrees. The light is reflected twice between a half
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
- Image: surface 22, plane.

| position | d3 | d20 | focal length | half field (deg) |
|---|---|---|---|---|
| 1 | 4.894 | 1.47 | 25.68 | 45.4 |
| 2 | 0.313 | 6.05 | 24.47 | 50 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 12 | air | pupil of the eye, stop |
| 2 | even asphere | 72.364 | 5.435 | 1.545 / 57 | element 1 |
| 3 | even asphere | -109.387 | d3 | air |  |
| 4 | sphere | infinity | 0.1 | 1.533 / 56 | absorptive polarizer |
| 5 | sphere | infinity | 0.1 | 1.533 / 56 | reflective polarizer |
| 6 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder |
| 7 | sphere | infinity | 1.87 | 1.657 / 20.9 | element 2 |
| 8 | sphere | 200 | 8.171 | 1.545 / 57 | element 3 |
| 9 | even asphere | -86.218 | 1.88 | 1.657 / 20.9 | element 4 |
| 10 | even asphere | -95.645 | -1.88 | mirror | half mirror |
| 11 | even asphere | -86.218 | -8.171 | 1.545 / 57 | element 3, passed again |
| 12 | sphere | 200 | -1.87 | 1.657 / 20.9 | element 2, passed again |
| 13 | sphere | infinity | -0.1 | 1.533 / 56 | phase retarder, passed again |
| 14 | sphere | infinity | -0.1 | 1.533 / 56 | reflective polarizer, passed again |
| 15 | sphere | infinity | 0.1 | mirror | reflective polarizer, used as a mirror |
| 16 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder, passed again |
| 17 | sphere | infinity | 1.87 | 1.657 / 20.9 | element 2, passed again |
| 18 | sphere | 200 | 8.171 | 1.545 / 57 | element 3, passed again |
| 19 | even asphere | -86.218 | 1.88 | 1.657 / 20.9 | element 4, passed again |
| 20 | even asphere | -95.645 | d20 | air |  |
| 21 | sphere | infinity | 0.1 | 1.533 / 56 | phase |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -7.5329E-05 | 1.0051E-06 | -1.0763E-08 | 7.5462E-11 | -3.1805E-13 | 7.3497E-16 | -6.9463E-19 |
| 3 | 0 | -8.0259E-05 | 5.4774E-07 | -3.1739E-09 | 8.1268E-12 | 1.9052E-14 | -1.622E-16 | 2.9328E-19 |
| 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | -1.8143E-05 | 8.0901E-08 | -1.5464E-10 | 1.0871E-13 | 0 | 0 | 0 |
| 10 | -28.052 | -1.6694E-06 | 3.5104E-09 | -1.345E-11 | 4.179E-14 | -1.1662E-16 | 1.7532E-19 | -1.0049E-22 |
| 11 | 0 | -1.8143E-05 | 8.0901E-08 | -1.5464E-10 | 1.0871E-13 | 0 | 0 | 0 |
| 19 | 0 | -1.8143E-05 | 8.0901E-08 | -1.5464E-10 | 1.0871E-13 | 0 | 0 | 0 |
| 20 | -28.052 | -1.6694E-06 | 3.5104E-09 | -1.345E-11 | 4.179E-14 | -1.1662E-16 | 1.7532E-19 | -1.0049E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.68 | mm | 0.09 | printed | Table 17 in text.md |
| f_2 | focal length | position 2 | 24.47 | mm | 0.09 | printed | Table 17 in text.md |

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
