# Mirror microscope objective for wafer inspection, NA 0.9, 150 nm, two-mirror example

- lens: US10309907B2/embodiment-5
- source: US10309907B2
- example: Tables 13 to 15, Fig. 10A, in text.md
- type: microscope objective, mirrors
- elements: 2
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.9
- wavelength_um: 0.15
- reading: AI

## Description

A microscope objective of 2 mirrors by KLA-Tencor that looks for faults on wafers with light of 150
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

- Object at a distance of 171.278 from surface 1.
- Stop: surface 2.
- Numerical aperture at the object 0.9.
- Field: object heights up to 0.04.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -146.366 | -118.122 | mirror |  |
| 2 | even asphere | -19.448 | 1455.914 | mirror | stop |
| 3 | sphere | infinity |  |  | image |

No glass.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.001254 | 1.07366E-10 | 1.11039E-15 | 1.1797E-18 | -1.6345E-22 | 1.27486E-26 | -5.00128E-31 | 9.13862E-36 |
| 2 | 0.220166 | 0 | 8.88067E-10 | -2.61603E-11 | -3.20567E-12 | 2.90172E-14 | -7.4826E-17 | -2.01052E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last mirror |  | 1455.914 | mm | 20.8 | printed | Tables 13 to 15 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Three signs in the text are wrong and were corrected: k of mirror 1 is printed 0.001254 and taken
  as -0.001254; C of mirror 2 (the term with r^8) is printed 2.61603E-11 and taken as -2.61603E-11;
  D of mirror 2 (r^10) is printed 3.20567E-12 and taken as -3.20567E-12. With the printed signs the
  light is blurred over more than ten thousand waves, with these three changed it is sharp to 0.18
  waves rms of 150 nm at the full aperture of 0.9.
- **Doubtful values:** `bf` is printed 1455.91, calculated 1436.1. This comes from the rounding: the
  image moves by the square of the magnification, so two thousandths of a millimeter at the object
  are half a meter at the image.
- Given here are the two mirrors that form the first image. In the patent the light goes on from
  this image: 289.287 behind it stands a concave mirror of radius -511.301, tilted by about 3
  degrees, which forms the final image at a distance of 1636.250.
- Each mirror but the second has a hole in the middle, and the second one hides the middle of the
  beam.
- The table was read by an AI from the text of the patent and traced before it was taken.
