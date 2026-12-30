# Remote focusing system of a laser scanning microscope, optical system 10a

- lens: US10890743B2/optical-system-10a
- source: US10890743B2
- example: Optical system 10a, first embodiment, in text.md
- type: microscope system
- elements: 39
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 1.04
- reading: AI

## Description

The lighting optics of a two-photon laser scanning microscope by Olympus Corporation, from the
patent "Illumination device and microscope device". A first objective makes a small light spot that
can be moved quickly along the axis, a relay lens turns the picture round, and a second objective of
the same kind (25x, for a tube lens of 180 mm) makes the spot again in the sample. The errors that
one objective makes away from its design depth are taken away by the other one, so the depth can be
changed without moving the sample.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 1040 nm, the design wavelength. The Abbe number is the one of the d line.

## System

- The object distance from surface 1 changes: see the table. The object lies in a medium of index
  1.34855.
- Stop: surface 34.
- Aperture: not given in the text. No expected value depends on it. Use a numerical aperture of 0.9
  at the object for drawings.
- Field: image heights up to 0.18.
- Image plane at the printed distance, the last thickness.

| position | object distance | d67 |
|---|---|---|
| 1 | 0.58248 | 0 |
| 2 | 0.3 | 0.3 |
| 3 | -0.03317 | 0.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.17 | 1.51226 / 54.41 | cover glass |
| 2 | infinity | 1.7293 | 1.32576 / 55.60 | immersion |
| 3 | infinity | 1.15 | 1.44999 / 67.83 |  |
| 4 | -5.9903 | 5.7088 | 1.75484 / 49.60 |  |
| 5 | -6.8605 | 0.477 | air |  |
| 6 | -36.5263 | 3.6 | 1.56010 / 71.30 |  |
| 7 | -13.6341 | 1.1825 | air |  |
| 8 | 24.2042 | 4 | 1.48987 / 81.14 |  |
| 9 | 126.6562 | 1.9 | 1.65413 / 38.15 |  |
| 10 | 15.1716 | 9 | 1.43328 / 94.93 |  |
| 11 | -17.894 | 0.5919 | air |  |
| 12 | 43.9925 | 1.9 | 1.65413 / 38.15 |  |
| 13 | 13.7154 | 9.6635 | 1.43327 / 94.97 |  |
| 14 | -12.6287 | 1.9 | 1.72470 / 52.64 |  |
| 15 | -21.88 | 0.27 | air |  |
| 16 | 10.9415 | 10.0246 | 1.48987 / 81.14 |  |
| 17 | 35.2043 | 2.1621 | 1.72470 / 52.64 |  |
| 18 | 6.0773 | 5.7728 | air |  |
| 19 | -8.0008 | 2.2 | 1.59791 / 44.27 |  |
| 20 | -15.3052 | 8.2967 | air |  |
| 21 | -18.6412 | 2.8 | 1.65413 / 38.15 |  |
| 22 | -12.2826 | 6.3468 | air |  |
| 23 | infinity | 25.7068 | air | pupil side of the first objective |
| 24 | 110.6634 | 4.77 | 1.47883 / 70.23 |  |
| 25 | -247.3168 | 3.87 | air |  |
| 26 | 73.674 | 3.6 | 1.47883 / 70.23 |  |
| 27 | 34.7035 | 96.8048 | air |  |
| 28 | 140.8427 | 8.7 | 1.43328 / 94.93 |  |
| 29 | -262.0466 | 0.75 | air |  |
| 30 | 240.2306 | 5.55 | 1.72470 / 52.64 |  |
| 31 | 140.8523 | 0.036 | 1.55050 / 43.79 |  |
| 32 | 140.8523 | 15.12 | 1.43328 / 94.93 |  |
| 33 | -425.016 | 114.9186 | air |  |
| 34 | infinity | 114.9186 | air | stop, pupil between the two halves of the relay |
| 35 | -181.4461 | 15.12 | 1.43328 / 94.93 |  |
| 36 | -165.2374 | 0.036 | 1.55050 / 43.79 |  |
| 37 | -165.2374 | 5.55 | 1.72470 / 52.64 |  |
| 38 | -262.0968 | 0.75 | air |  |
| 39 | 1074.0239 | 8.7 | 1.43328 / 94.93 |  |
| 40 | -79.7588 | 96.8048 | air |  |
| 41 | -29.26 | 3.6 | 1.47883 / 70.23 |  |
| 42 | -42.7144 | 3.87 | air |  |
| 43 | 213.2307 | 4.77 | 1.47883 / 70.23 |  |
| 44 | -100.7479 | 30.8636 | air |  |
| 45 | infinity | 6.3468 | air |  |
| 46 | 12.2826 | 2.8 | 1.65413 / 38.15 |  |
| 47 | 18.6412 | 8.2967 | air |  |
| 48 | 15.3052 | 2.2 | 1.59791 / 44.27 |  |
| 49 | 8.0008 | 5.7728 | air |  |
| 50 | -6.0773 | 2.1621 | 1.72470 / 52.64 |  |
| 51 | -35.2043 | 10.0246 | 1.48987 / 81.14 |  |
| 52 | -10.9415 | 0.27 | air |  |
| 53 | 21.88 | 1.9 | 1.72470 / 52.64 |  |
| 54 | 12.6287 | 9.6635 | 1.43327 / 94.97 |  |
| 55 | -13.7154 | 1.9 | 1.65413 / 38.15 |  |
| 56 | -43.9925 | 0.5919 | air |  |
| 57 | 17.894 | 9 | 1.43328 / 94.93 |  |
| 58 | -15.1716 | 1.9 | 1.65413 / 38.15 |  |
| 59 | -126.6562 | 4 | 1.48987 / 81.14 |  |
| 60 | -24.2042 | 1.1825 | air |  |
| 61 | 13.6341 | 3.6 | 1.56010 / 71.30 |  |
| 62 | 36.5263 | 0.477 | air |  |
| 63 | 6.8605 | 5.7088 | 1.75484 / 49.60 |  |
| 64 | 5.9903 | 1.15 | 1.44999 / 67.83 |  |
| 65 | infinity | 1.7293 | 1.32576 / 55.60 | immersion |
| 66 | infinity | 0.17 | 1.51226 / 54.41 |  |
| 67 | infinity | d67 | 1.34855 / 57.71 | cover glass, then the sample |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial image distance from the last surface | position 1 | 0 | mm | 0.003 | printed | table of D1 and D68, optical system 10a |
| bf_2 | paraxial image distance from the last surface | position 2 | 0.3 | mm | 0.003 | printed | table of D1 and D68, optical system 10a |
| bf_3 | paraxial image distance from the last surface | position 3 | 0.6 | mm | 0.003 | printed | table of D1 and D68, optical system 10a |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the light spot in front of the first cover glass as surface 1, so surface n here
  is surface n + 1 there.
- Stop: the patent names no stop. Surface 34 is the plane in the middle of the relay (surface 35 of
  the patent), where the pupils of the two objectives are pictured.
- The three positions are for a spot 0.3 mm above, at and 0.3 mm below the design depth. A negative
  object distance means that the spot of the first objective lies inside its cover glass.
- With a numerical aperture of 0.9 the light on the axis meets within a third of a wavelength at all
  three positions, so the whole table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
