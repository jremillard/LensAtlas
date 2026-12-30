# Camera viewfinder through the lens with erector, wide angle, second version

- lens: US6373640B1/table-8
- source: US6373640B1
- example: Table 8, FIG. 8
- type: viewfinder
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 27
- wavelength_um: 0.5461
- reading: AI

## Description

The viewfinder path of a digital camera. The camera lens makes a picture in the air. A group of
small plastic lenses turns it upright again and a last lens shows it to the eye. A mirror can switch
the same lens to the sensor or show a small display to the eye.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indexes are for 546.1 nm, the first of the three wavelengths. V is formed with the two others.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 30.
- Aperture: 3.9 mm diameter at the stop.
- Half field: 27 degrees.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.428322 | 0.9 | 1.622861 / 60.09 | SK16 |
| 2 | 5.264807 | 1.8 | air |  |
| 3 | 25.88634 | 2.3 | 1.590088 / 30.09 | CARBO, asphere |
| 4 | -13.147298 | 0.9 | air | asphere |
| 5 | -5.586438 | 0.9 | 1.492067 / 57.47 | ACRYL, asphere |
| 6 | -21.017589 | 14.716078 | air | asphere |
| 7 | infinity | 0.507589 | air | aperture stop |
| 8 | 8.797807 | 1.685317 | 1.518721 / 63.98 | BK7 |
| 9 | infinity | 2.806641 | air |  |
| 10 | -11.48177 | 0.8 | 1.590088 / 30.09 | CARBO, asphere |
| 11 | 9.519598 | 0.2949 | air | asphere |
| 12 | 7.892082 | 2.4 | 1.492067 / 57.47 | ACRYL, asphere |
| 13 | -6.194107 | 10.5 | air | asphere |
| 14 | 4.68369 | 2 | 1.492067 / 57.47 | ACRYL, asphere |
| 15 | -11.658735 | 0.098643 | air | asphere |
| 16 | 13.470819 | 0.5 | 1.812646 / 25.20 | SFL6 |
| 17 | 4.443796 | 2.123842 | air |  |
| 18 | infinity | 12.3 | air |  |
| 19 | 3.511585 | 2.311483 | 1.492067 / 57.47 | ACRYL, asphere |
| 20 | -11.720395 | 0.1 | air | asphere |
| 21 | 119.755418 | 1 | 1.812634 / 25.23 | O_S-TIH6 |
| 22 | 3.44173 | 1.860835 | 1.518721 / 63.98 | BK7 |
| 23 | 25.524272 | 4.138714 | air |  |
| 24 | -6.491437 | 1.9988 | 1.492067 / 57.47 | ACRYL, asphere |
| 25 | -2.577963 | 2.667953 | air | asphere |
| 26 | -2.00024 | 4.750643 | 1.492067 / 57.47 | ACRYL, asphere |
| 27 | -3.40154 | 20.910131 | air | asphere |
| 28 | 19.06 | 2.356339 | 1.716158 / 53.62 | LAK8 |
| 29 | -19.06 | 19 | air |  |
| 30 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 6.88E-04 | 2.6056E-05 | -2.354E-06 | 6.1824E-08 |
| 4 | 0 | 4.18E-04 | 5.7715E-05 | -5.2267E-06 | 1.1921E-07 |
| 5 | 0 | 1.894E-03 | 6.2928E-05 | -5.7992E-06 | 1.4496E-07 |
| 6 | 0 | 7.68E-04 | 1.3743E-06 | -1.8943E-06 | 2.1847E-08 |
| 10 | 0 | -1.532E-03 | 9.3532E-06 | -8.0189E-07 | 8.3468E-08 |
| 11 | -1 | -1.127E-03 | -2.3637E-05 | 5.1934E-07 | 2.1492E-08 |
| 12 | 0 | -9.26E-04 | -2.945E-05 | 7.5574E-07 | 1.4333E-09 |
| 13 | 0 | 1.98E-04 | 2.1728E-05 | -3.0731E-07 | 1.4342E-08 |
| 14 | 0.651558 | -2.636E-03 | 5.95E-04 | -8.0327E-05 | 3.1929E-06 |
| 15 | 0 | 2.612E-03 | 4.07E-04 | -8.8695E-05 | 5.3038E-06 |
| 19 | 0 | -3.164E-03 | -1.08E-04 | -3.4837E-05 | 2.0711E-06 |
| 20 | 0 | -1.4113E-06 | 1.166E-06 | -3.0281E-05 | 4.0762E-06 |
| 24 | 0 | -1.3526E-02 | -7.6E-04 | 5.0699E-05 | 5.3031E-05 |
| 25 | 0 | -1.338E-03 | 8.92E-04 | -2.7895E-05 | 3.0407E-05 |
| 26 | 0 | 9.01E-04 | 6.055E-03 | -1.036E-03 | 4.19E-04 |
| 27 | 0 | -3.58E-04 | 4.79E-04 | -4.1519E-05 | 4.1619E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 0.41068 |  | 0.0103 | printed | radius of the entrance pupil divided by the radius of the exit pupil |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnification is the entrance pupil radius divided by the exit pupil radius, both printed. The
  patent also gives a "paraxial magnification", 0.443210, which is of another kind.
- The table is for the shortest focal length of the zoom lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
