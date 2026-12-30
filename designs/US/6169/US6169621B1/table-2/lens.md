# Afocal lens for laser projection on a dome, 13 elements, angle magnification 8.5

- lens: US6169621B1/table-2
- source: US6169621B1
- example: Table II in text.md
- type: afocal lens for laser projection
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 10.588
- magnification: 8.5 (angles)
- wavelength_um: 0.54607
- reading: AI

## Description

A lens by Carl Zeiss Jena GmbH for a laser projector that fills a dome with a picture. Seven
scanning mirrors stand in its large entrance pupil. The lens makes each beam angle about 8.5 times
as large and sends all beams through one small exit pupil, up to 90 degrees from the axis. It has 13
elements with spherical surfaces only.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are for the e line (546.1 nm).

## System

- Object at infinity.
- Stop: 189 in front of surface 1.
- Entrance pupil diameter 14.5.
- Half field: 10.588 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 338.7 | 14 | 1.7343 / 28.2 | element 1 |
| 2 | 127.8 | 35 | 1.5544 / 63.2 | element 2 |
| 3 | -266.5 | 1.8 | air |  |
| 4 | 158.7 | 21 | 1.5544 / 63.2 | element 3 |
| 5 | infinity | 1.8 | air |  |
| 6 | 90.3 | 35 | 1.6099 / 56.3 | element 4 |
| 7 | 171.7 | 10.5 | 1.5848 / 40.5 | element 5 |
| 8 | 57 | 130.4 | air |  |
| 9 | 115.9 | 14 | 1.6539 / 55.6 | element 6 |
| 10 | -210.1 | 1.8 | air |  |
| 11 | 115.9 | 14 | 1.6539 / 55.6 | element 7 |
| 12 | -210.1 | 1.8 | air |  |
| 13 | 122.6 | 19.2 | 1.6099 / 56.3 | element 8 |
| 14 | -43.8 | 7 | 1.7617 / 27.3 | element 9 |
| 15 | 31.5 | 24.5 | 1.6539 / 55.6 | element 10 |
| 16 | 334.9 | 10.1 | air |  |
| 17 | 39.6 | 49.7 | 1.6942 / 30.9 | element 11 |
| 18 | 258.2 | 21.1 | air |  |
| 19 | -20.9 | 7 | 1.6539 / 55.6 | element 12 |
| 20 | -130.3 | 30.3 | air |  |
| 21 | -40.8 | 12.2 | 1.6099 / 56.3 | element 13 |
| 22 | -96.1 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angle_3p647deg | angle of the chief ray to the axis behind the lens, absolute value | field 3.647 degrees | 31.003 | deg | 0.4 | printed | Table I in text.md |
| angle_6p488deg | angle of the chief ray to the axis behind the lens, absolute value | field 6.488 degrees | 55.15 | deg | 0.7 | printed | Table I in text.md |
| angle_9p622deg | angle of the chief ray to the axis behind the lens, absolute value | field 9.622 degrees | 81.787 | deg | 1.1 | printed | Table I in text.md |
| angle_10p588deg | angle of the chief ray to the axis behind the lens, absolute value | field 10.588 degrees | 90 | deg | 1.3 | printed | Table I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The angles from the table are about 1 % larger than the printed ones: 31.30, 55.75, 82.67 and
  91.07 degrees. The printed angles are exactly 8.5 times the angle in front of the lens, so they
  are the round design aim; light that enters parallel leaves parallel within 0.003 degrees for
  every mm of height, which proves the table.
- The patent heads the columns n_c and v_c. The numbers are those of the glasses at the e line
  (SF10: 1.7343 / 28.2).
- At the edge of the field the light leaves the last surface at a right angle to the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
