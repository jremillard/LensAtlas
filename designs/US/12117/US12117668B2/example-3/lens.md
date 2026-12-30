# Projector for smart glasses, folded, 3 lenses and a prism, 7.98 mm

- lens: US12117668B2/example-3
- source: US12117668B2
- example: Numerical Example 3, in text.md
- type: head-mounted display
- elements: 5
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.983
- half_field_deg: 20.2
- wavelength_um: 0.5876
- reading: AI

## Description

The small projector of a head-mounted display from the patent "Propagation optical system, virtual
image display apparatus, and head-mounted display" by Ricoh Company, Ltd. A prism with a curved
first face and a mirror folds the light of a tiny display, 3 plastic lenses make it parallel, and a
flat light guide takes it to the eye.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative between the two mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- A mirror is listed as if light met it squarely, as in the patent: the turn of the axis is not in
  the table. The material before and after a mirror is that of the row before it.

## System

- Object at a distance of 0 from surface 1.
- Stop: not given in the text. Use surface 13, the front face of the light guide.
- Aperture: not given in the text. No expected value depends on it. Use 3 mm diameter at the stop.
- Field: object heights up to 2.915.
- No image: the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.7 | 1.51633/64.14 | cover glass of the display |
| 2 | sphere | infinity | 0.69 | air |  |
| 3 | even asphere | -12.167 | 0.07 | 1.53100/56 | prism, front part |
| 4 | sphere | infinity | 3.91 | 1.53100/56 | prism |
| 5 | sphere | infinity | -3.91 | mirror | flat mirror inside the prism |
| 6 | sphere | infinity | -0.2 | air |  |
| 7 | even asphere | -3.633 | -1.82 | 1.53100/56 |  |
| 8 | even asphere | 10.186 | -0.21 | air |  |
| 9 | even asphere | -14.687 | -0.9 | 1.63200/23 |  |
| 10 | even asphere | -2.748 | -1.36 | air |  |
| 11 | even asphere | -7.922 | -1.32 | 1.53100/56 |  |
| 12 | even asphere | 11.014 | -0.2 | air |  |
| 13 | sphere | infinity | -2.5 | 1.53100/56 | front face of the light guide, stop |
| 14 | sphere | infinity | 40 | mirror | flat mirror inside the light guide |
| 15 | sphere | infinity | 15 | air | last face of the light guide |
| 16 | sphere | infinity | 0 | air | pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.33122E-02 | 3.27756E-03 | -3.8115E-04 | 1.79355E-05 |
| 7 | 0 | 3.93806E-03 | 4.65968E-04 | -7.54827E-05 | 4.48743E-06 |
| 8 | 0 | -7.4124E-03 | 4.06446E-04 | -6.89203E-05 | 4.20058E-06 |
| 9 | 0 | -1.00229E-02 | 3.09027E-04 | 1.24355E-05 | 9.67164E-07 |
| 10 | 0 | -5.96071E-03 | 9.89743E-04 | 9.20465E-05 | 1.40364E-05 |
| 11 | 0 | -7.9311E-03 | -2.23266E-04 | -2.32526E-05 | -7.01616E-06 |
| 12 | 0 | -4.21422E-03 | -2.14825E-04 | -8.60067E-05 | -1.27931E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angle | angle of the chief ray behind the last surface | from the object height 2.915, through the center of the stop | 20.2 | deg | 0.4 | printed | common data of the numerical examples in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Surface 9: the table prints A8 = 1.24355E-06. The table of Example 4, which repeats the terms of
  this example, has 1.24355E-05. With it all rays from one point of the display leave parallel (17.1
  to 17.2 degrees from the height 2.5 mm); with the other value they spread over more than 1 degree.
  1.24355E-05 is used.
- The object is the display, 3 mm by 5 mm; 2.915 mm is half of its diagonal. The patent prints the
  diagonal angle of view of 40.4 degrees.
- The calculated angle is 20.19 degrees. The focal length is calculated, not printed.
- The eye relief of 15 mm is printed. The light guide is 40 mm long: rays at the edge of the field
  reach the eye by further reflections in it, which the table does not describe, so do not trace the
  whole field to the last surface.
- Index and Abbe number of the plastics are rounded in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
