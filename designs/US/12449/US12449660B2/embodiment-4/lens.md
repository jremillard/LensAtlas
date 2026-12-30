# Headset eyepiece, 4 elements, 23.37 to 22.86 mm

- lens: US12449660B2/embodiment-4
- source: US12449660B2
- example: Embodiment 4, in text.md
- type: headset eyepiece
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 23.37 to 22.86
- f_number: not given
- half_field_deg: 46.75 to 53
- wavelength_um: 0.555
- reading: AI

## Description

A headset eyepiece from the patent "Optical lens assembly and head-mounted electronic device". It
has 4 elements and nine aspheric surfaces and three conic surfaces. The focal length is 23.37 to
22.86 mm, with a half field of 46.75 to 53 degrees. The light is reflected twice between a half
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

| position | d5 | d19 | focal length | half field (deg) |
|---|---|---|---|---|
| 1 | 4.146 | 3.831 | 23.37 | 46.75 |
| 2 | 0.5 | 7.477 | 22.86 | 53 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 12 | air | pupil of the eye, stop |
| 2 | even asphere | 58.643 | 10 | 1.544 / 55.9 | element 1 |
| 3 | even asphere | -29.22 | 0.3 | air |  |
| 4 | even asphere | -22.755 | 2 | 1.657 / 20.9 | element 2 |
| 5 | even asphere | -95.81 | d5 | air |  |
| 6 | sphere | infinity | 0.1 | 1.533 / 56 | absorptive polarizer |
| 7 | sphere | infinity | 0.1 | 1.533 / 56 | reflective polarizer |
| 8 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder |
| 9 | sphere | infinity | 2.2 | 1.657 / 20.9 | element 3 |
| 10 | even asphere | -199.744 | 7.943 | 1.544 / 55.9 | element 4 |
| 11 | even asphere | -80.509 | -7.943 | mirror | half mirror |
| 12 | even asphere | -199.744 | -2.2 | 1.657 / 20.9 | element 3, passed again |
| 13 | sphere | infinity | -0.1 | 1.533 / 56 | phase retarder, passed again |
| 14 | sphere | infinity | -0.1 | 1.533 / 56 | reflective polarizer, passed again |
| 15 | sphere | infinity | 0.1 | mirror | reflective polarizer, used as a mirror |
| 16 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder, passed again |
| 17 | sphere | infinity | 2.2 | 1.657 / 20.9 | element 3, passed again |
| 18 | even asphere | -199.744 | 7.943 | 1.544 / 55.9 | element 4, passed again |
| 19 | even asphere | -80.509 | d19 | air |  |
| 20 | sphere | infinity | 0.1 | 1.533 / 56 | phase |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -39.003 | -4.5753E-06 | 6.3327E-09 | -2.7924E-11 | -8.5008E-14 | -2.6158E-16 | -5.8357E-19 | 2.5334E-21 |
| 3 | 0.22815 | -1.1909E-05 | 5.0548E-08 | -1.1527E-10 | 1.2912E-14 | 3.2351E-16 | -1.6431E-19 | -3.6462E-21 |
| 4 | 0 | 3.2665E-05 | -1.4709E-09 | 1.0219E-11 | 2.2909E-14 | 4.8941E-17 | 6.5312E-20 | -5.4035E-23 |
| 5 | 0 | -1.3739E-06 | 1.3075E-08 | -9.5546E-13 | -9.9601E-15 | -2.1086E-17 | -1.408E-20 | 3.4736E-23 |
| 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 1.0194E-05 | -1.0112E-08 | 1.0254E-12 | 4.172E-15 | -1.0619E-18 | -6.7911E-21 | 7.9595E-24 |
| 11 | -14.538 | 1.1025E-07 | -1.4534E-09 | -2.2956E-13 | 5.2677E-16 | 4.1338E-19 | -1.2806E-22 | -3.5248E-25 |
| 12 | 0 | 1.0194E-05 | -1.0112E-08 | 1.0254E-12 | 4.172E-15 | -1.0619E-18 | -6.7911E-21 | 7.9595E-24 |
| 18 | 0 | 1.0194E-05 | -1.0112E-08 | 1.0254E-12 | 4.172E-15 | -1.0619E-18 | -6.7911E-21 | 7.9595E-24 |
| 19 | -14.538 | 1.1025E-07 | -1.4534E-09 | -2.2956E-13 | 5.2677E-16 | 4.1338E-19 | -1.2806E-22 | -3.5248E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.37 | mm | 0.09 | printed | Table 13 in text.md |
| f_2 | focal length | position 2 | 22.86 | mm | 0.09 | printed | Table 13 in text.md |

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
