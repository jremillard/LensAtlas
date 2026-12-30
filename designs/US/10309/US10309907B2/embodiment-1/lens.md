# Mirror microscope objective for wafer inspection, NA 0.9, 150 nm, first four-mirror example

- lens: US10309907B2/embodiment-1
- source: US10309907B2
- example: Tables 1 to 3, Fig. 6A, in text.md
- type: microscope objective, mirrors
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 600
- numerical_aperture: 0.9
- wavelength_um: 0.15
- reading: AI

## Description

A microscope objective of 4 mirrors by KLA-Tencor that looks for faults on wafers with light of 150
nm, from the patent "All reflective wafer defect inspection and review systems and methods". Mirrors
have no color error, so a wide range of deep ultraviolet light can be used at once.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The system has only mirrors.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 149.547 from surface 1.
- Stop: surface 1.
- Numerical aperture at the object 0.9.
- Field: object heights up to 0.05.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -112.918 | -74.677 | mirror | stop |
| 2 | even asphere | -39.52 | 264.006 | mirror |  |
| 3 | even asphere | -196.558 | -169.232 | mirror |  |
| 4 | even asphere | -97.42 | 7450.505 | mirror |  |
| 5 | sphere | infinity |  |  | image |

No glass.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0.88479 | 1.0314E-06 | -7.3632E-11 | 5.0828E-13 |
| 3 | -7.6649 | -1.1499E-07 | 6.5016E-12 | 0 |
| 4 | 40.8288 | 5.4572E-06 | 6.7763E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last mirror |  | 7450.505 | mm | 501 | printed | Tables 1 to 3 |
| magnification | lateral magnification |  | 600 |  | 40 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced with the full numerical aperture of 0.9 (from 10 % of the aperture on), the light on the
  axis is sharp to 0.08 waves of 150 nm rms, after moving the object by 1.3 thousandths of a
  millimeter. So the whole table with its aspheric terms is right.
- **Doubtful values:** `bf` is printed 7450.51, calculated 6973.4; `magnification` is printed 600,
  calculated 561.6. This comes from the rounding: the image moves by the square of the
  magnification, so two thousandths of a millimeter at the object are half a meter at the image.
- Each mirror but the second has a hole in the middle, and the second one hides the middle of the
  beam.
- The table was read by an AI from the text of the patent and traced before it was taken.
