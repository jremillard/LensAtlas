# Zoom lens of a digital camera with filter plates and a field lens, f = 6.48 to 18 mm

- lens: US6373640B1/table-11
- source: US6373640B1
- example: Table 11, FIG. 11
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.48 to 18
- f_number: 2.8929 to 4.186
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

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 6.48 | 2.8929 | 30 | 15.0264 | 14.3918 | 0.9837 |
| 2 | 11.7 | 3.4821 | 17 | 4.683 | 19.902 | 0.9414 |
| 3 | 18 | 4.186 | 11.5 | 0.1952 | 26.6149 | 0.9171 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.544055 | 0.9 | 1.622861 / 60.09 | SK16 |
| 2 | 5.460716 | 1.7 | air |  |
| 3 | 17.593077 | 2.3 | 1.590088 / 30.09 | CARBO, asphere |
| 4 | -19.036559 | 1 | air | asphere |
| 5 | -6.0461 | 0.9 | 1.492067 / 57.47 | ACRYL, asphere |
| 6 | -20.822267 | d6 | air | asphere |
| 7 | infinity | 1.183557 | air | aperture stop |
| 8 | 8.79908 | 1.955184 | 1.518721 / 63.98 | BK7 |
| 9 | 256.496333 | 1.929345 | air |  |
| 10 | -11.70029 | 0.736296 | 1.590088 / 30.09 | CARBO, asphere |
| 11 | 10.699288 | 0.280512 | air | asphere |
| 12 | 8.786224 | 2.1 | 1.492067 / 57.47 | ACRYL, asphere |
| 13 | -6.281592 | d13 | air | asphere |
| 14 | infinity | 1 | 1.524582 / 59.24 | K5 |
| 15 | infinity | 0 | air |  |
| 16 | 52.250817 | 0.7 | 1.590088 / 30.09 | CARBO, asphere |
| 17 | infinity | 0 | air |  |
| 18 | infinity | 0.55 | 1.524582 / 59.24 | K5 |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 4.19E-04 | 2.3388E-05 | -6.3827E-07 | 5.2304E-08 |
| 4 | 0 | -2.14E-04 | 4.1433E-05 | -1.3688E-06 | 8.5189E-08 |
| 5 | 0 | 1.265E-03 | 1.0913E-05 | 1.4144E-07 | 1.3214E-08 |
| 6 | 0 | 8.92E-04 | -3.3345E-05 | 1.0561E-06 | -3.2621E-08 |
| 10 | 0 | -9.73E-04 | -4.3581E-05 | -3.7466E-07 | 1.9466E-07 |
| 11 | -1 | -5.64E-04 | -6.266E-05 | -1.4575E-06 | 1.907E-07 |
| 12 | 0 | -7.44E-04 | -2.8429E-05 | -5.7369E-07 | 6.9789E-08 |
| 13 | 0 | 1.51E-04 | 6.0152E-06 | 1.5846E-06 | -3.2143E-08 |
| 16 | 0 | -9.38E-04 | -1.0709E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.48 | mm | 0.0259 | printed | table of the variable distances |
| f_2 | focal length | position 2 | 11.7 | mm | 0.0468 | printed | table of the variable distances |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | table of the variable distances |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index table leaves out BK7. The value of the other tables is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
