# Zoom lens of a digital camera with a field lens, f = 6.48 to 18 mm

- lens: US6373640B1/table-10
- source: US6373640B1
- example: Table 10, FIG. 10
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.48 to 17.9998
- f_number: 2.8928 to 4.4999
- half_field_deg: 11.5 to 29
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

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 6.48 | 2.8928 | 29 | 18.1208 | 14.4674 | -0.0065 |
| 2 | 11.6999 | 3.7742 | 17 | 7.7999 | 20.0261 | 0.0193 |
| 3 | 17.9998 | 4.4999 | 11.5 | 3.3243 | 26.7805 | -0.0038 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.413395 | 0.9 | 1.622861 / 60.09 | SK16 |
| 2 | 5.227829 | 2.09504 | air |  |
| 3 | 19.014267 | 1.797981 | 1.590088 / 30.09 | CARBO, asphere |
| 4 | -18.648485 | 0.806985 | air | asphere |
| 5 | -6.293434 | 0.75 | 1.492067 / 57.47 | ACRYL, asphere |
| 6 | -21.265424 | d6 | air | asphere |
| 7 | infinity | 0.09796 | air | aperture stop |
| 8 | 6.318702 | 2.048937 | 1.518721 / 63.98 | BK7 |
| 9 | 255.789301 | 0.799291 | air |  |
| 10 | -83.171319 | 0.736296 | 1.590088 / 30.09 | CARBO, asphere |
| 11 | 6.161775 | 0.39947 | air | asphere |
| 12 | 11.637225 | 1.450868 | 1.492067 / 57.47 | ACRYL, asphere |
| 13 | -7.981294 | d13 | air | asphere |
| 14 | 26.292159 | 3 | 1.492067 / 57.47 | ACRYL, asphere |
| 15 | infinity | d15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 5.25E-04 | 5.2921E-06 | 6.4048E-07 | -1.2484E-08 |
| 4 | 0 | 8.2291E-05 | 2.2189E-05 | 0 | 0 |
| 5 | 0 | 1.992E-03 | -3.2276E-05 | 1.5702E-06 | -1.7914E-08 |
| 6 | 0 | 1.371E-03 | -7.1855E-05 | 2.7308E-06 | -6.9841E-08 |
| 10 | 0 | -4.828E-03 | 4.31E-04 | -1.8971E-05 | 3.5408E-07 |
| 11 | -1 | -5.244E-03 | 3.04E-04 | -1.6356E-06 | -2.9487E-07 |
| 12 | 0 | -1.425E-03 | -2E-04 | 2.2988E-05 | -1.0207E-06 |
| 13 | 0 | -6.9382E-05 | 4.1678E-06 | -4.9882E-07 | -1.4936E-07 |
| 14 | 0 | -9.31E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.48 | mm | 0.0259 | printed | table of the variable distances |
| f_2 | focal length | position 2 | 11.6999 | mm | 0.0468 | printed | table of the variable distances |
| f_3 | focal length | position 3 | 17.9998 | mm | 0.072 | printed | table of the variable distances |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the example has a variable image distance that is close to zero.
- The table was read by an AI from the text of the patent and traced before it was taken.
