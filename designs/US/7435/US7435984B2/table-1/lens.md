# Alignment microscope for an exposure machine in vacuum, 27x

- lens: US7435984B2/table-1
- source: US7435984B2
- example: Table 1, in text.md
- type: microscope system
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -9.6332
- magnification: 27.0
- wavelength_um: 0.82
- reading: AI

## Description

An optical system by Canon that finds the alignment marks in a machine for printing computer chips,
with infrared light of 820 nm, from the patent "Imaging optical system and exposure apparatus". A
first part makes a picture twice the size of the mark, a second part enlarges it 13.5 times. It is
laid out so that the picture stays in focus when the air is pumped out.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 820 nm; the patent prints only the values for the d line.

## System

- Object at a distance of 97 from surface 1.
- Stop: surface 5.
- Aperture: numerical aperture 0.0006.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 63.35 | 1.509926 |  |
| 2 | infinity | 50 | air |  |
| 3 | infinity | 5.5 | 1.689068 |  |
| 4 | -132.1073 | 191.6043 | air |  |
| 5 | infinity | 38.3957 | air | aperture stop |
| 6 | 107.17 | 5 | 1.629724 |  |
| 7 | -69.3428 | 2.1 | air |  |
| 8 | -29.3717 | 3 | 1.481913 |  |
| 9 | 54.9626 | 3.3 | air |  |
| 10 | 127.758 | 5 | 1.731674 |  |
| 11 | -31.1992 | 3 | air |  |
| 12 | -38.0253 | 1.5 | 1.509897 |  |
| 13 | 101.8728 | 4.5 | air |  |
| 14 | infinity | 5 | 1.509926 |  |
| 15 | infinity | 3 | air |  |
| 16 | infinity | 10 | 1.509926 |  |
| 17 | infinity | 337.2491 | air |  |
| 18 | infinity | 13.9081 | air |  |
| 19 | infinity | 4 | 1.731674 |  |
| 20 | -24.5481 | 1.7 | air |  |
| 21 | 50.7748 | 2.5 | 1.481913 |  |
| 22 | 48.7204 | 5 | air |  |
| 23 | 16.5623 | 5 | 1.481913 |  |
| 24 | -889.4372 | 7 | air |  |
| 25 | infinity | 264.6794 | air |  |

The patent prints index and Abbe number for the d line. The indices at 820 nm are those of glasses
of today with these numbers: 1.51633/64.1: S-BSL7, 1.509926; 1.70000/48.1: S-LAM51, 1.689068;
1.63854/55.4: S-BSM18, 1.629724; 1.48749/70.2: S-FSL5, 1.481913; 1.74400/44.8: S-LAM2, 1.731674;
1.51742/52.4: S-NSL36, 1.509897.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length, whole system |  | -9.6332 | mm | 0.01 | printed | text |
| magnification | lateral magnification |  | 27 |  | 2.3 | printed | text |
| bf | paraxial image distance from the last surface |  | 264.6794 | mm | 22 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `bf` is printed 264.6794, calculated 286; `magnification` is printed 27,
  calculated 29.2. The system is very sensitive: the light forms a picture on the way, printed
  337.2491 behind surface 17 and calculated 337.34, 2.00 times the size of the object. From the
  printed place the second part gives an image distance of 264.6 and a magnification of 13.50, as
  printed (13.5). So the table is right, and the small difference comes from the last digits of the
  indices.
- The numbers of the surfaces are one less than in the patent, which counts the object plane.
- The plane plates are windows and prisms of the machine.
- The table was read by an AI from the text of the patent and traced before it was taken.
