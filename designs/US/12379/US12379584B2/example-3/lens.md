# Eyepiece for an electronic viewfinder, 5 elements, 20.98 mm

- lens: US12379584B2/example-3
- source: US12379584B2
- example: Example 3, in text.md
- type: viewfinder eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 20.98
- half_field_deg: 21.54
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for the electronic viewfinder of a camera, by Fujifilm. It has 5 lens elements and 8
aspheric surfaces. The lenses move together to set the sight of the user, and the pupil lies 15 mm
behind the last cover glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 17.
- Aperture: not given in the text. No expected value depends on it. Use 4 mm diameter at the stop
  for drawings.
- Field: object heights up to 8.2.
- No image: the light leaves at -1, -5.5 and +3.5 diopters, as if from a point (minus) or toward a
  point (plus) at 1 m and 0.182 m in front of the eye; 0.286 m behind it. The last surface is the
  pupil of the eye.

| position | d4 | d14 |
|---|---|---|
| 1 | 3.1982 | 2.4504 |
| 2 | 1.2435 | 4.4051 |
| 3 | 5.153 | 0.4957 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.519 / 64.9 | cover glass |
| 2 | infinity | 4 | air |  |
| 3 | infinity | 0.5 | 1.519 / 64.9 | cover glass |
| 4 | infinity | d4 | air |  |
| 5 | -957.5923 | 6.4997 | 1.76583 / 51.42 | element 1, asphere |
| 6 | -12.4209 | 3.1022 | air | asphere |
| 7 | -10.9923 | 1.4646 | 1.63351 / 23.63 | element 2, asphere |
| 8 | 561.6821 | 0.5002 | air | asphere |
| 9 | -108.6848 | 3.0251 | 1.73856 / 54.14 | element 3 |
| 10 | -30.2524 | 1.0007 | air |  |
| 11 | -23.4699 | 3.7458 | 1.72392 / 55.3 | element 4, asphere |
| 12 | -16.9672 | 0.3 | air | asphere |
| 13 | -92.754 | 2.9123 | 1.72358 / 55.32 | element 5, asphere |
| 14 | -27.652 | d14 | air | asphere |
| 15 | infinity | 0.8 | 1.49023 / 57.5 | cover glass |
| 16 | infinity | 15 | air | to the image |
| 17 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0 | -6.5412651E-05 | 1.1493802E-07 | 2.2928271E-09 | 1.6236705E-11 | 4.74465E-13 | -9.3012853E-16 | -4.126886E-18 | -3.2742739E-19 | 1.9504649E-21 |
| 6 | 0 | 1.1314183E-04 | -3.5090225E-07 | 8.0558013E-09 | -3.9730885E-11 | 4.9872961E-13 | -3.0412385E-15 | 2.5434273E-17 | 3.4800018E-20 | -1.7249762E-22 |
| 7 | 0 | 1.8238985E-04 | -5.6910515E-07 | 9.4319123E-10 | 1.7822726E-11 | 3.2206739E-14 | -6.9491673E-16 | -6.0594063E-18 | -4.2800802E-21 | -1.4620702E-22 |
| 8 | 0 | -1.2225328E-05 | -2.2749529E-08 | -6.5448884E-11 | -5.1634759E-13 | -2.3025359E-15 | -3.5153752E-17 | -4.0094272E-19 | 2.3785796E-21 | 1.2400457E-23 |
| 11 | 0 | 2.9858049E-06 | 2.0014534E-08 | 8.5849807E-11 | 1.437452E-13 | 3.5173207E-15 | 7.8945317E-18 | 3.6792224E-19 | 4.2453449E-22 | -7.2162145E-25 |
| 12 | 0 | 5.4698464E-06 | -4.8291856E-08 | -3.9395572E-11 | 1.6276201E-13 | 3.7436118E-16 | 7.8473008E-19 | 2.7294789E-20 | 1.2360577E-21 | 6.3051968E-24 |
| 13 | 0 | -4.7041746E-06 | 9.9703256E-09 | -7.5182313E-11 | 7.6743727E-13 | 3.20715E-15 | 2.0615319E-17 | 2.4757759E-19 | -2.0313912E-22 | -6.1287537E-24 |
| 14 | 0 | 8.3964067E-06 | -3.5252409E-08 | 1.8295009E-10 | 7.3699883E-13 | 9.1927854E-16 | 3.3386548E-17 | -3.7161273E-20 | 2.2388076E-22 | -9.2469308E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.98 | mm | 0.02 | printed | table 10 in text.md |
| dioptre_1 | convergence of the light behind the last surface | at the pupil of the eye, position 1 | -1 | 1/m | 0.85 | printed | table 10 in text.md |
| f_2 | focal length | position 2 | 20.98 | mm | 0.02 | printed | table 10 in text.md |
| dioptre_2 | convergence of the light behind the last surface | at the pupil of the eye, position 2 | -5.5 | 1/m | 0.85 | printed | table 10 in text.md |
| f_3 | focal length | position 3 | 20.98 | mm | 0.02 | printed | table 10 in text.md |
| dioptre_3 | convergence of the light behind the last surface | at the pupil of the eye, position 3 | 3.5 | 1/m | 0.85 | printed | table 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the display, on surface 1.
- The patent prints the whole apparent field for each setting; at position 1 it is 43.08 degrees.
- KA of the patent is 1 plus the usual conic constant.
- At the pupil of the eye the table gives about 0.4 to 0.8 diopters less than printed at all three
  settings, although focal length and field agree. The patent may measure the diopters in another
  way.
- The table was read by an AI from the text of the patent and traced before it was taken.
