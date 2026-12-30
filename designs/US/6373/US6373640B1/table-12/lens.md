# Zoom lens of a digital camera with a field lens and a cover plate, f = 6.48 to 18 mm

- lens: US6373640B1/table-12
- source: US6373640B1
- example: Table 12, FIG. 12
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.48 to 17.9998
- f_number: 2.8928 to 4.4999
- half_field_deg: 11.5 to 30
- wavelength_um: 0.5461
- reading: AI

## Description

The camera lens of the switchable system: it can serve the sensor or the viewfinder. Two moving
groups, the first negative and the second positive, change the focal length. A weak lens in front of
the sensor straightens the light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indexes are for 546.1 nm, the first of the three wavelengths. V is formed with the two others,
  480 and 643.8 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 6.48 | 2.8928 | 30 | 14.7161 | 14.4079 | 1.036 |
| 2 | 11.6999 | 3.7742 | 17 | 4.5903 | 20.1265 | 1.0687 |
| 3 | 17.9998 | 4.4999 | 11.5 | 0.1946 | 27.0647 | 1.0707 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.428322 | 0.9 | 1.622861 / 60.09 | SK16 |
| 2 | 5.264807 | 1.8 | air |  |
| 3 | 25.88634 | 2.3 | 1.590088 / 30.09 | CARBO, asphere |
| 4 | -13.147298 | 0.9 | air | asphere |
| 5 | -5.586438 | 0.9 | 1.492067 / 57.47 | ACRYL, asphere |
| 6 | -21.017589 | d6 | air | asphere |
| 7 | infinity | 0.507589 | air | aperture stop |
| 8 | 8.797807 | 1.685317 | 1.518721 / 63.98 | BK7 |
| 9 | infinity | 2.806641 | air |  |
| 10 | -11.48177 | 0.8 | 1.590088 / 30.09 | CARBO, asphere |
| 11 | 9.519598 | 0.2949 | air | asphere |
| 12 | 7.892082 | 2.4 | 1.492067 / 57.47 | ACRYL, asphere |
| 13 | -6.194107 | d13 | air | asphere |
| 14 | 47.852306 | 1 | 1.590088 / 30.09 | CARBO, asphere |
| 15 | infinity | 0 | air |  |
| 16 | infinity | 0.55 | 1.524582 / 59.24 | K5 |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 6.88E-04 | 2.6056E-05 | -2.354E-06 | 6.1824E-08 |
| 4 | 0 | 4.18E-04 | 5.7715E-05 | -5.2267E-06 | 1.1921E-07 |
| 5 | 0 | 1.894E-03 | 6.2928E-05 | -5.7992E-06 | 1.4496E-07 |
| 6 | 0 | 7.68E-04 | 1.3743E-06 | -1.8943E-06 | 2.1847E-08 |
| 10 | 0 | -1.532E-03 | 9.3532E-06 | -8.0189E-07 | 8.3468E-08 |
| 11 | -1 | -1.127E-03 | -2.3637E-05 | 5.1934E-07 | 2.1492E-08 |
| 12 | 0 | -9.26E-04 | -2.945E-05 | 7.5574E-07 | 1.4333E-08 |
| 13 | 0 | 1.98E-04 | 2.1728E-05 | -3.0731E-07 | 1.4342E-08 |
| 14 | 0 | -1.195E-03 | 5.0738E-05 | -1.5837E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.48 | mm | 0.0259 | printed | table of the variable distances |
| f_2 | focal length | position 2 | 11.6999 | mm | 0.0468 | printed | table of the variable distances |
| f_3 | focal length | position 3 | 17.9998 | mm | 0.072 | printed | table of the variable distances |
| bf_1 | back focal length | position 1 | 1.036 | mm | 0.00414 | printed | table |
| bf_2 | back focal length | position 2 | 1.0687 | mm | 0.00427 | printed | table |
| bf_3 | back focal length | position 3 | 1.0707 | mm | 0.00428 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
