# Headset eyepiece, 3 elements, 25.91 to 24.66 mm

- lens: US12449660B2/embodiment-2
- source: US12449660B2
- example: Embodiment 2, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 25.91 to 24.66
- f_number: not given
- half_field_deg: 45 to 50
- wavelength_um: 0.555
- reading: AI

## Description

A headset eyepiece from the patent "Optical lens assembly and head-mounted electronic device". It
has 3 elements and seven aspheric surfaces and three conic surfaces. The focal length is 25.91 to
24.66 mm, with a half field of 45 to 50 degrees. The light is reflected twice between a half mirror
and a reflective polarizer, so the eyepiece is short. The table gives 2 positions.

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
| 1 | 5.09 | 1.083 | 25.91 | 45 |
| 2 | 0.3 | 5.873 | 24.66 | 50 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 12 | air | pupil of the eye, stop |
| 2 | even asphere | 114.783 | 5.251 | 1.544 / 55.9 | element 1 |
| 3 | even asphere | -70.92 | d3 | air |  |
| 4 | sphere | infinity | 0.1 | 1.533 / 56 | absorptive polarizer |
| 5 | sphere | infinity | 0.1 | 1.533 / 56 | reflective polarizer |
| 6 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder |
| 7 | sphere | infinity | 8.559 | 1.544 / 55.9 | element 2 |
| 8 | even asphere | -70.046 | 3.787 | 1.661 / 21 | element 3 |
| 9 | even asphere | -98.349 | -3.787 | mirror | half mirror |
| 10 | even asphere | -70.046 | -8.559 | 1.544 / 55.9 | element 2, passed again |
| 11 | sphere | infinity | -0.1 | 1.533 / 56 | phase retarder, passed again |
| 12 | sphere | infinity | -0.1 | 1.533 / 56 | reflective polarizer, passed again |
| 13 | sphere | infinity | 0.1 | mirror | reflective polarizer, used as a mirror |
| 14 | sphere | infinity | 0.1 | 1.533 / 56 | phase retarder, passed again |
| 15 | sphere | infinity | 8.559 | 1.544 / 55.9 | element 2, passed again |
| 16 | even asphere | -70.046 | 3.787 | 1.661 / 21 | element 3, passed again |
| 17 | even asphere | -98.349 | d17 | air |  |
| 18 | sphere | infinity | 0.1 | 1.533 / 56 | phase |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -8.4795 | -1.0458E-04 | 1.9169E-06 | -2.877E-08 | 2.7359E-10 | -1.5173E-12 | 4.4962E-15 | -5.4338E-18 |
| 3 | 4.8915 | -1.0951E-04 | 1.3655E-06 | -1.7617E-08 | 1.5101E-10 | -7.6414E-13 | 2.0601E-15 | -2.2155E-18 |
| 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | 1.3411 | -8.0111E-05 | 1.0501E-06 | -7.051E-09 | 2.6831E-11 | -5.9221E-14 | 7.2046E-17 | -3.7869E-20 |
| 9 | 3.4004 | -9.5783E-07 | 5.498E-08 | -3.962E-10 | 1.4457E-12 | -2.9684E-15 | 3.282E-18 | -1.5342E-21 |
| 10 | 1.3411 | -8.0111E-05 | 1.0501E-06 | -7.051E-09 | 2.6831E-11 | -5.9221E-14 | 7.2046E-17 | -3.7869E-20 |
| 16 | 1.3411 | -8.0111E-05 | 1.0501E-06 | -7.051E-09 | 2.6831E-11 | -5.9221E-14 | 7.2046E-17 | -3.7869E-20 |
| 17 | 3.4004 | -9.5783E-07 | 5.498E-08 | -3.962E-10 | 1.4457E-12 | -2.9684E-15 | 3.282E-18 | -1.5342E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.91 | mm | 0.09 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 24.66 | mm | 0.09 | printed | Table 5 in text.md |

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
