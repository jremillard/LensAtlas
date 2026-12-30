# Mirror microscope objective for wafer inspection, NA 0.9, 150 nm, third four-mirror example

- lens: US10309907B2/embodiment-3
- source: US10309907B2
- example: Tables 7 to 9, Fig. 8A, in text.md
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

- Object at a distance of 157.323 from surface 1.
- Stop: surface 2.
- Numerical aperture at the object 0.9.
- Field: object heights up to 0.3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -122.701 | -82.6 | mirror |  |
| 2 | even asphere | -31.832 | 267.167 | mirror | stop |
| 3 | even asphere | -191.926 | -144.556 | mirror |  |
| 4 | even asphere | 37.768 | 7415.136 | mirror |  |
| 5 | sphere | infinity |  |  | image |

No glass.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.658427906934E-09 | 1.609647797197E-13 | -1.347001379159E-17 | 1.095494290976E-21 | -6.988103428614E-26 | 3.015617933325E-30 | -7.294695680611E-35 |
| 2 | 0.42587 | -1.052336435148E-07 | 4.401725405392E-09 | -6.625792430788E-12 | 1.733567859893E-14 | -1.726773286631E-17 | 3.105239842147E-21 | 1.413905328328E-23 |
| 3 | -0.22289 | -2.231615839053E-10 | 7.276856317415E-13 | -2.110999066024E-16 | 3.461628704008E-20 | -3.545058575841E-24 | 2.013482077954E-28 | -4.534659523936E-33 |
| 4 | -22.088 | -4.301249019964E-07 | 2.528441055646E-07 | -1.644836352646E-09 | 7.874009569371E-12 | -1.745099678309E-14 | -9.338577639994E-17 | 8.907790150107E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last mirror |  | 7415.136 | mm | 628.2 | printed | Tables 7 to 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced with the full numerical aperture of 0.9 (from 10 % of the aperture on), the light on the
  axis is sharp to 0.10 waves of 150 nm rms, after moving the object by 1.2 thousandths of a
  millimeter. So the whole table with its aspheric terms is right.
- **Doubtful values:** `bf` is printed 7415.14, calculated 6816.8. This comes from the rounding: the
  image moves by the square of the magnification, so two thousandths of a millimeter at the object
  are half a meter at the image.
- The patent prints QC4, QC6 and so on, factors of the Forbes polynomials Qcon with an outer radius:
  mirrors 1 to 4 120.52, 23.254, 78.445 and 11.172 mm. The table here holds the same shapes as
  powers of r, calculated from them.
- Each mirror but the second has a hole in the middle, and the second one hides the middle of the
  beam.
- The table was read by an AI from the text of the patent and traced before it was taken.
