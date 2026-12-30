# Projector for smart glasses, folded, 4 lenses and a prism, 8 mm

- lens: US12117668B2/example-2
- source: US12117668B2
- example: Numerical Example 2, in text.md
- type: head-mounted display
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.996
- half_field_deg: 20.2
- wavelength_um: 0.5876
- reading: AI

## Description

The small projector of a head-mounted display from the patent "Propagation optical system, virtual
image display apparatus, and head-mounted display" by Ricoh Company, Ltd. A prism with a curved
first face and a mirror folds the light of a tiny display, 4 plastic lenses make it parallel, and a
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
- Stop: not given in the text. Use surface 15, the front face of the light guide.
- Aperture: not given in the text. No expected value depends on it. Use 3 mm diameter at the stop.
- Field: object heights up to 2.915.
- No image: the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.7 | 1.51633/64.14 | cover glass of the display |
| 2 | sphere | infinity | 0.74 | air |  |
| 3 | even asphere | -9.076 | 0.2 | 1.53100/56 | prism, front part |
| 4 | sphere | infinity | 3.33 | 1.53100/56 | prism |
| 5 | sphere | infinity | -3.33 | mirror | flat mirror inside the prism |
| 6 | sphere | infinity | -0.2 | air |  |
| 7 | even asphere | -3.401 | -1.97 | 1.53100/56 |  |
| 8 | even asphere | -10.308 | -0.2 | air |  |
| 9 | even asphere | -9.181 | -0.9 | 1.63200/23 |  |
| 10 | even asphere | -8.112 | -0.49 | air |  |
| 11 | even asphere | 8.185 | -0.9 | 1.63200/23 |  |
| 12 | even asphere | -45.685 | -0.31 | air |  |
| 13 | even asphere | -5.744 | -1.87 | 1.53100/56 |  |
| 14 | even asphere | 10.493 | -2.41 | air |  |
| 15 | sphere | infinity | -2.5 | 1.53100/56 | front face of the light guide, stop |
| 16 | sphere | infinity | 40 | mirror | flat mirror inside the light guide |
| 17 | sphere | infinity | 15 | air | last face of the light guide |
| 18 | sphere | infinity | 0 | air | pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -7.225E-03 | 1.63236E-03 | -1.85308E-04 | 9.70352E-06 |
| 7 | -0.432 | 2.0612E-03 | -9.47981E-05 | 1.66334E-05 | 4.75536E-07 |
| 8 | 0 | 2.83483E-03 | -6.8824E-04 | 6.71537E-05 | -1.30766E-06 |
| 9 | 0 | 3.10423E-03 | 5.10299E-06 | -8.36927E-06 | 7.1706E-07 |
| 10 | 0 | -8.41433E-04 | 5.49936E-04 | -2.5469E-05 | 3.48044E-07 |
| 11 | 0 | -1.531E-02 | 6.47798E-04 | -1.24491E-06 | -7.39231E-07 |
| 12 | 0 | -1.65665E-02 | 7.39132E-04 | -1.66701E-05 | -2.03975E-07 |
| 13 | 0 | -3.21299E-03 | 6.83154E-04 | -4.19542E-05 | 1.34518E-06 |
| 14 | 2.559 | -1.12778E-03 | 1.6463E-04 | -2.38108E-05 | 1.50396E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angle | angle of the chief ray behind the last surface | from the object height 2.915, through the center of the stop | 20.2 | deg | 0.4 | printed | common data of the numerical examples in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The object is the display, 3 mm by 5 mm; 2.915 mm is half of its diagonal. The patent prints the
  diagonal angle of view of 40.4 degrees.
- The calculated angle is 20.16 degrees. The focal length is calculated, not printed.
- The eye relief of 15 mm is printed. The light guide is 40 mm long: rays at the edge of the field
  reach the eye by further reflections in it, which the table does not describe, so do not trace the
  whole field to the last surface.
- Index and Abbe number of the plastics are rounded in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
