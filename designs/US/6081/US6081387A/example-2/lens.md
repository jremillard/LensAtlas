# Projection lens for a television tube, corrected for heat

- lens: US6081387A/example-2
- source: US6081387A
- example: Example 2, table 4
- type: projection lens, television tube
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 77.5
- f_number: 1.1
- half_field_deg: 39.0
- wavelength_um: 0.5461
- reading: AI

## Description

One of three equal lenses of a projection television, one for each color. Three plastic aspheres and
a glass lens with most of the power stand in front of a cooling liquid that touches the picture
tube. The plastic lenses near the tube make up for the change of the liquid when it warms up.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm). The patent prints no Abbe numbers.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 788.9 from surface 1.
- Stop: not given in the text. Use surface 6. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39 degrees.
- Image: surface 12, sphere with the radius -350.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.583 | 6.5 | 1.49383 | asphere |
| 2 | 126.617 | 13.9 | air | asphere |
| 3 | 154.637 | 21 | 1.59142 |  |
| 4 | -96.571 | 1.02 | air |  |
| 5 | 184.87 | 10.5 | 1.49383 | asphere |
| 6 | 211.081 | 10.95 | air | asphere |
| 7 | -1347.357 | 10 | 1.49383 | asphere |
| 8 | -92.136 | 28.85 | air | asphere |
| 9 | -47.322 | 4 | 1.49383 | shell lens, asphere |
| 10 | -45 | 9.24 | 1.44500 | cooling liquid |
| 11 | infinity | 14.1 | 1.56560 | faceplate of the picture tube |
| 12 | -350 |  |  | image |

Materials are given by their index at the e line.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.68942E-05 | -2.5033E-06 | 5.91103E-08 | -1.90038E-09 | -3.05387E-12 | 4.19677E-13 | -1.40839E-17 |
| 2 | 0 | -8.76774E-06 | 1.87831E-06 | -9.33932E-08 | 1.69119E-09 | 1.00747E-13 | -1.17847E-13 | 6.66865E-17 |
| 5 | 0 | -2.30678E-06 | -4.9961E-07 | 5.30881E-09 | -1.10262E-09 | 7.37703E-11 | -8.25932E-13 | -5.90196E-17 |
| 6 | 0 | -8.87462E-06 | -8.88655E-07 | -1.33587E-07 | 2.85493E-09 | 1.38636E-11 | -6.06054E-13 | 2.7937E-17 |
| 7 | 0 | -6.1864E-06 | -3.71957E-06 | 1.82565E-07 | -9.30718E-09 | 4.28082E-11 | 3.33172E-12 | -4.98459E-16 |
| 8 | 0 | -4.83849E-05 | 3.39259E-06 | -1.09831E-07 | -9.75855E-10 | -9.38666E-12 | 2.11516E-12 | -2.47364E-16 |
| 9 | 0 | -3.34528E-04 | 2.58582E-05 | -9.20688E-07 | 6.73642E-09 | 5.74517E-12 | 5.9336E-12 | -3.0779E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f0 | focal length | with the phosphor side of the faceplate (radius -350 mm) as a last surface to air | 77.5 | mm | 0.31 | printed | text and conditions |
| f_G1 | focal length of lens group 1, surfaces 1 to 2 | in air | 443.3 | mm | 3.55 | printed | conditions under table 4 |
| f_G2 | focal length of lens group 2, surfaces 3 to 4 | in air | 103.7 | mm | 0.83 | printed | conditions under table 4 |
| f_G34 | focal length of lens groups 3 and 4 together, surfaces 5 to 8 | in air | 190.3 | mm | 1.52 | printed | conditions under table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space behind surface 6 is printed as 3.95 mm. The printed focal length of groups 3 and 4
  together (190.3 mm), the printed focal length of the whole lens and the place of the image all
  need 7.0 mm more. The same 7.0 mm are missing in all three examples of the patent, probably
  because a row for the stop was left out of the tables. So 10.95 mm is used. With the printed
  number the image would lie 12 mm behind the tube.
- Object distance: the table has no distance to the screen. The one used here follows from the
  printed magnification of 9.2. The rays of the full opening then meet the axis within a few tenths
  of a mm of the phosphor.
- F-number and half field: the text gives them for example 1 and says that the specification is the
  same here.
- Stop: the text does not tell its place. A narrow bundle through the middle of surface 6 meets on the
  curved phosphor within 0.07 mm (root mean square) at the corner, 39 degrees, and within 0.04 mm up to 30
  degrees. Through the middle of surface 1 it would be 0.5 mm at the corner. So surface 6 is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
