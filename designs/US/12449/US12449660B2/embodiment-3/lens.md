# Headset eyepiece, 4 elements, 30.44 to 28.02 mm

- lens: US12449660B2/embodiment-3
- source: US12449660B2
- example: Embodiment 3, in text.md
- type: headset eyepiece
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 30.44 to 28.02
- f_number: not given
- half_field_deg: 40.2 to 50.55
- wavelength_um: 0.555
- reading: AI

## Description

A headset eyepiece from the patent "Optical lens assembly and head-mounted electronic device". It
has 4 elements and eight aspheric surfaces and three conic surfaces. The focal length is 30.44 to
28.02 mm, with a half field of 40.2 to 50.55 degrees. The light is reflected twice between a half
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
- Image: surface 20, plane.

| position | d4 | d18 | focal length | half field (deg) |
|---|---|---|---|---|
| 1 | 13.662 | 0.5 | 30.44 | 40.2 |
| 2 | 3.469 | 10.694 | 28.02 | 50.55 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 12 | air | pupil of the eye, stop |
| 2 | even asphere | 96.503 | 5 | 1.545 / 57 | element 1 |
| 3 | even asphere | -45.015 | 3.493 | 1.657 / 20.9 | element 2 |
| 4 | even asphere | -110.5 | d4 | air |  |
| 5 | sphere | infinity | 0.1 | 1.533 / 56 | absorptive polarizer |
| 6 | sphere | infinity | 0.1 | 1.533 / 56 | reflective polarizer |
| 7 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder |
| 8 | sphere | infinity | 8.779 | 1.545 / 57 | element 3 |
| 9 | even asphere | -95.417 | 2.1 | 1.657 / 20.9 | element 4 |
| 10 | even asphere | -108.941 | -2.1 | mirror | half mirror |
| 11 | even asphere | -95.417 | -8.779 | 1.545 / 57 | element 3, passed again |
| 12 | sphere | infinity | -0.1 | 1.533 / 56 | phase retarder, passed again |
| 13 | sphere | infinity | -0.1 | 1.533 / 56 | reflective polarizer, passed again |
| 14 | sphere | infinity | 0.1 | mirror | reflective polarizer, used as a mirror |
| 15 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder, passed again |
| 16 | sphere | infinity | 8.779 | 1.545 / 57 | element 3, passed again |
| 17 | even asphere | -95.417 | 2.1 | 1.657 / 20.9 | element 4, passed again |
| 18 | even asphere | -108.941 | d18 | air |  |
| 19 | sphere | infinity | 0.1 | 1.533 / 56 | phase |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -3.0459E-05 | 2.133E-07 | -1.4594E-09 | 6.7669E-12 | -1.8937E-14 | 2.8369E-17 | -1.7346E-20 |
| 3 | -4.6146 | -4.1028E-05 | 5.2651E-07 | -2.4409E-09 | 5.204E-12 | -4.1224E-15 | 0 | 0 |
| 4 | 0 | -3.5348E-05 | 1.8735E-07 | -8.7176E-10 | 2.5943E-12 | -4.737E-15 | 4.8445E-18 | -2.0634E-21 |
| 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | -14.168 | -1.1243E-05 | 1.5013E-08 | -1.3717E-11 | 3.2206E-15 | 0 | 0 | 0 |
| 10 | -18.292 | -6.1588E-07 | 6.9116E-10 | -3.4429E-12 | 1.0949E-14 | -2.0675E-17 | 1.9312E-20 | -7.0858E-24 |
| 11 | -14.168 | -1.1243E-05 | 1.5013E-08 | -1.3717E-11 | 3.2206E-15 | 0 | 0 | 0 |
| 17 | -14.168 | -1.1243E-05 | 1.5013E-08 | -1.3717E-11 | 3.2206E-15 | 0 | 0 | 0 |
| 18 | -18.292 | -6.1588E-07 | 6.9116E-10 | -3.4429E-12 | 1.0949E-14 | -2.0675E-17 | 1.9312E-20 | -7.0858E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.44 | mm | 0.09 | printed | Table 9 in text.md |
| f_2 | focal length | position 2 | 28.02 | mm | 0.09 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display, as the patent prints it. The two mirrors are met at
  the surfaces with the material "mirror"; in front of and behind them the light goes through the
  same faces, which are listed again.
- The focal length is printed for light of 0.555 um. The table has the index for the d line only,
  which makes the focal length about 0.2 % longer.
- The light passes each face up to three times, so the values must be the same each time. The text
  prints other ones for the material of surface 11 (1.657 / 20.9); the material of surface 16 (1.657
  / 20.9); the material of surface 17 (1.545 / 57). The file has the value of the first pass
  everywhere, and only that gives the printed focal length.
- Surface 1 here is the row "0 Stop" of the patent, so all numbers are one higher than in the text.
- Position 1 is for a near point, position 2 for a far point. The patent does not print the two
  distances. From the table, the picture on the display is seen at about 0.1 m and at about 1 m, so
  a distant object is imaged behind the display. The field and the focal length are printed for
  both.
- The table was read by an AI from the text of the patent and traced before it was taken.
