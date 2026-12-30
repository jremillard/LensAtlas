# Projection lens for a television tube, corrected for heat

- lens: US6081387A/example-3
- source: US6081387A
- example: Example 3, table 5
- type: projection lens, television tube
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 77.6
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

- Object at a distance of 790.1 from surface 1.
- Stop: not given in the text. Use surface 6. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39 degrees.
- Image: surface 12, sphere with the radius -350.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.884 | 6.5 | 1.49383 | asphere |
| 2 | 129.379 | 14 | air | asphere |
| 3 | 168.387 | 20 | 1.59142 |  |
| 4 | -90.342 | 1.2 | air |  |
| 5 | 231.936 | 9 | 1.49383 | asphere |
| 6 | 318.53 | 14.54 | air | asphere |
| 7 | 1357.89 | 8.5 | 1.49383 | asphere |
| 8 | -121.945 | 27.67 | air | asphere |
| 9 | -48.815 | 4 | 1.49383 | shell lens, asphere |
| 10 | -45 | 9.24 | 1.44500 | cooling liquid |
| 11 | infinity | 14.1 | 1.56560 | faceplate of the picture tube |
| 12 | -350 |  |  | image |

Materials are given by their index at the e line.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.44095E-05 | -2.58231E-06 | 5.84728E-08 | -1.92544E-09 | -4.48762E-12 | 3.86425E-13 | 3.2772E-18 |
| 2 | 0 | -9.65318E-06 | 1.94048E-06 | -9.76061E-08 | 1.68234E-09 | 1.87336E-12 | -8.52746E-14 | 1.38583E-17 |
| 5 | 0 | 7.29028E-07 | -6.54176E-07 | 8.54509E-09 | -1.05866E-09 | 7.62347E-11 | -7.66596E-13 | -6.81724E-17 |
| 6 | 0 | -7.35794E-06 | -6.75104E-07 | -1.23404E-07 | 3.00334E-09 | 1.77574E-11 | -5.97151E-13 | -4.88865E-17 |
| 7 | 0 | 5.58232E-06 | -3.55523E-06 | 1.97478E-07 | -8.47007E-09 | 6.4676E-11 | 3.31989E-12 | -1.26959E-15 |
| 8 | 0 | -4.27221E-05 | 3.76013E-06 | -1.19546E-07 | -3.1589E-10 | 8.25041E-12 | 2.22764E-12 | -7.36831E-16 |
| 9 | 0 | -2.90344E-04 | 2.12294E-05 | -7.95632E-07 | 7.60148E-09 | 5.66648E-12 | 3.13935E-12 | -1.78424E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f0 | focal length | with the phosphor side of the faceplate (radius -350 mm) as a last surface to air | 77.6 | mm | 0.31 | printed | text and conditions |
| f_G1 | focal length of lens group 1, surfaces 1 to 2 | in air | 432.1 | mm | 3.46 | printed | conditions under table 5 |
| f_G2 | focal length of lens group 2, surfaces 3 to 4 | in air | 102.4 | mm | 0.82 | printed | conditions under table 5 |
| f_G34 | focal length of lens groups 3 and 4 together, surfaces 5 to 8 | in air | 204.3 | mm | 1.63 | printed | conditions under table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space behind surface 6 is printed as 7.54 mm. The printed focal length of groups 3 and 4
  together (204.3 mm), the printed focal length of the whole lens and the place of the image all
  need 7.0 mm more. The same 7.0 mm are missing in all three examples of the patent, probably
  because a row for the stop was left out of the tables. So 14.54 mm is used. With the printed
  number the image would lie 12 mm behind the tube.
- Object distance: the table has no distance to the screen. The one used here follows from the
  printed magnification of 9.2. The rays of the full opening then meet the axis within a few tenths
  of a mm of the phosphor.
- F-number and half field: the text gives them for example 1 and says that the specification is the
  same here.
- Stop: the text does not tell its place. A narrow bundle through the middle of surface 6 meets on the
  curved phosphor within 0.1 mm (root mean square) at the corner, 39 degrees, and within 0.04 mm up to 30
  degrees. Through the middle of surface 1 it would be 0.8 mm at the corner. So surface 6 is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
