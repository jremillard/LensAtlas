# Zoom lens of a digital camera with a field lens, f = 6.48 to 18 mm

- lens: US6373640B1/table-9
- source: US6373640B1
- example: Table 9, FIG. 9
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.48 to 18
- f_number: 2.8929 to 4.5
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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 |
|---|---|---|---|---|---|
| 1 | 6.48 | 2.8929 | 29 | 17.7824 | 14.4697 |
| 2 | 11.7 | 3.7742 | 17 | 7.2911 | 19.9486 |
| 3 | 18 | 4.5 | 11.5 | 2.7346 | 26.5739 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.718375 | 0.9 | 1.622861 / 60.09 | SK16 |
| 2 | 5.180316 | 2.128085 | air |  |
| 3 | 25.02212 | 1.698906 | 1.590088 / 30.09 | CARBO, asphere |
| 4 | -14.881818 | 0.745285 | air | asphere |
| 5 | -8.047344 | 0.75 | 1.492067 / 57.47 | ACRYL, asphere |
| 6 | -90.777547 | d6 | air | asphere |
| 7 | infinity | 0.099049 | air | aperture stop |
| 8 | 7.269058 | 1.625025 | 1.492067 / 57.47 | ACRYL, asphere |
| 9 | -13.149202 | 1.055737 | air | asphere |
| 10 | -6.482657 | 0.903827 | 1.590088 / 30.09 | CARBO, asphere |
| 11 | 55.611723 | 0.310774 | air | asphere |
| 12 | 338.084521 | 2.001306 | 1.489142 / 70.24 | FK5 |
| 13 | -6.426239 | d13 | air |  |
| 14 | 34.305559 | 3 | 1.492067 / 57.47 | ACRYL, asphere |
| 15 | infinity | -0.003250332 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 8.86E-04 | 1.2326E-05 | 1.1968E-06 | -4.4145E-08 |
| 4 | 0 | 7.24E-04 | 2.054E-05 | 0 | 0 |
| 5 | 0 | -2.0255E-05 | 3.746E-05 | 3.0624E-07 | -1.229E-08 |
| 6 | 0 | -6.93E-04 | 2.2323E-05 | 9.3019E-07 | -6.3603E-08 |
| 8 | 0 | 3.81E-04 | 6.6355E-05 | -8.865E-07 | 5.2665E-07 |
| 9 | 0 | 2.213E-03 | 1.83E-04 | -1.2291E-05 | 9.4402E-07 |
| 10 | -1 | 6.257E-03 | -3.23E-04 | -7.683E-07 | 3.5456E-07 |
| 11 | 0 | 5.164E-03 | -3.57E-04 | 5.986E-06 | 2.5789E-07 |
| 14 | 0 | -6.79E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.48 | mm | 0.0259 | printed | table of the variable distances |
| f_2 | focal length | position 2 | 11.7 | mm | 0.0468 | printed | table of the variable distances |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | table of the variable distances |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
