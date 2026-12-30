# Mirror microscope objective for wafer inspection, NA 0.9, 150 nm, second four-mirror example

- lens: US10309907B2/embodiment-2
- source: US10309907B2
- example: Tables 4 to 6, Fig. 7A, in text.md
- type: microscope objective, mirrors
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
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

- Object at a distance of 142.809 from surface 1.
- Stop: surface 2.
- Numerical aperture at the object 0.9.
- Field: object heights up to 0.08.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -111.963 | -74.677 | mirror |  |
| 2 | sphere | -26.787 | 180.415 | mirror | stop |
| 3 | even asphere | -120.101 | -90.363 | mirror |  |
| 4 | even asphere | 20.209 | 8370.089 | mirror |  |
| 5 | sphere | infinity |  |  | image |

No glass.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.55643 | -2.269613082257E-08 | -9.043706072685E-13 | 1.288910457562E-17 | -1.265943925006E-20 | 1.897808926864E-24 |
| 4 | -1.9344 | -6.359909842683E-06 | -3.570367762141E-08 | 9.202040134423E-11 | -6.123361262297E-13 | 1.21740713942E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last mirror |  | 8370.089 | mm | 311.2 | printed | Tables 4 to 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced with the full numerical aperture of 0.9 (from 10 % of the aperture on), the light on the
  axis is sharp to 0.13 waves of 150 nm rms, after moving the object by 0.2 thousandths of a
  millimeter. So the whole table with its aspheric terms is right.
- **Doubtful values:** `bf` is printed 8370.09, calculated 8666.4. This comes from the rounding: the
  image moves by the square of the magnification, so two thousandths of a millimeter at the object
  are half a meter at the image.
- The patent prints QC4, QC6 and so on, factors of the Forbes polynomials Qcon with an outer radius:
  mirror 3 59.823 mm, mirror 4 12.487 mm. The table here holds the same shapes as powers of r,
  calculated from them.
- Curvatures in Table 6 are printed without their minus sign for mirror 3; the radius of Table 4 is
  used.
- Each mirror but the second has a hole in the middle, and the second one hides the middle of the
  beam.
- The table was read by an AI from the text of the patent and traced before it was taken.
