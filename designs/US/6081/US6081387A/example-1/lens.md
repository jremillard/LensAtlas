# Projection lens for a television tube, corrected for heat

- lens: US6081387A/example-1
- source: US6081387A
- example: Example 1, table 1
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

- Object at a distance of 791.6 from surface 1.
- Stop: not given in the text. Use surface 6. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39 degrees.
- Image: surface 12, sphere with the radius -350.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.725 | 6.5 | 1.49383 | asphere |
| 2 | 124.311 | 14 | air | asphere |
| 3 | 170.089 | 21 | 1.59142 |  |
| 4 | -91.994 | 1.2 | air |  |
| 5 | 178.461 | 10.5 | 1.49383 | asphere |
| 6 | 267.383 | 12.24 | air | asphere |
| 7 | 2719.667 | 10 | 1.49383 | asphere |
| 8 | -117.583 | 27.22 | air | asphere |
| 9 | -46.187 | 4 | 1.49383 | shell lens, asphere |
| 10 | -45 | 9.24 | 1.44500 | cooling liquid |
| 11 | infinity | 14.1 | 1.56560 | faceplate of the picture tube |
| 12 | -350 |  |  | image |

Materials are given by their index at the e line.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.87681E-05 | -2.5936E-06 | 5.81068E-08 | -1.92555E-09 | -4.42802E-12 | 3.823E-13 | 8.86046E-18 |
| 2 | 0 | -1.10425E-05 | 2.02083E-06 | -9.47722E-08 | 1.60407E-09 | 5.87873E-14 | -1.32955E-13 | 6.46745E-17 |
| 5 | 0 | -6.70834E-06 | -2.61121E-07 | 4.43894E-09 | -1.29716E-09 | 7.4518E-11 | -7.39091E-13 | -5.32993E-17 |
| 6 | 0 | -1.09845E-05 | -9.4734E-07 | -1.30142E-07 | 2.95619E-09 | 1.70295E-11 | -5.75044E-13 | -1.16618E-17 |
| 7 | 0 | 6.685E-06 | -3.94174E-06 | 1.90456E-07 | -8.51355E-09 | 6.89058E-11 | 3.78982E-12 | -1.35098E-15 |
| 8 | 0 | -2.86167E-05 | 3.17981E-06 | -1.21156E-07 | 1.416E-10 | 1.46289E-11 | 2.22359E-12 | -7.48012E-16 |
| 9 | 0 | -3.10913E-04 | 2.23803E-05 | -7.83962E-07 | 6.81945E-09 | 5.73234E-12 | 3.64569E-12 | -2.0565E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f0 | focal length | with the phosphor side of the faceplate (radius -350 mm) as a last surface to air | 77.6 | mm | 0.31 | printed | text and conditions |
| f_G1 | focal length of lens group 1, surfaces 1 to 2 | in air | 444.3 | mm | 3.55 | printed | conditions under table 1 |
| f_G2 | focal length of lens group 2, surfaces 3 to 4 | in air | 104 | mm | 0.83 | printed | conditions under table 1 |
| f_G34 | focal length of lens groups 3 and 4 together, surfaces 5 to 8 | in air | 193.5 | mm | 1.55 | printed | conditions under table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space behind surface 6 is printed as 5.24 mm. The printed focal length of groups 3 and 4
  together (193.5 mm), the printed focal length of the whole lens and the place of the image all
  need 7.0 mm more. The same 7.0 mm are missing in all three examples of the patent, probably
  because a row for the stop was left out of the tables. So 12.24 mm is used. With the printed
  number the image would lie 12 mm behind the tube.
- Object distance: the table has no distance to the screen. The one used here follows from the
  printed magnification of 9.2. The rays of the full opening then meet the axis within a few tenths
  of a mm of the phosphor.
- Stop: the text does not tell its place. A narrow bundle through the middle of surface 6 meets on the
  curved phosphor within 0.4 mm (root mean square) at the corner, 39 degrees, and within 0.04 mm up to 30
  degrees. Through the middle of surface 1 it would be 2.2 mm at the corner. So surface 6 is used here.
- The patent also gives the indexes of a warm lens (tables 2 and 3). They are not filed as lenses of
  their own.
- The table was read by an AI from the text of the patent and traced before it was taken.
