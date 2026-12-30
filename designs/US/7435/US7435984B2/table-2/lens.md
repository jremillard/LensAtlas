# First part of an alignment microscope, 2x

- lens: US7435984B2/table-2
- source: US7435984B2
- example: Table 2, in text.md
- type: microscope relay lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 198.24
- magnification: -2.0
- wavelength_um: 0.82
- reading: AI

## Description

An optical system by Canon that finds the alignment marks in a machine for printing computer chips,
with infrared light of 820 nm, from the patent "Imaging optical system and exposure apparatus". It
is laid out so that the picture stays in focus when the air is pumped out.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 820 nm; the patent prints only the values for the d line.

## System

- Object at a distance of 97 from surface 1.
- Stop: surface 5.
- Aperture: numerical aperture 0.0087.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 63.35 | 1.509926 |  |
| 2 | infinity | 50 | air |  |
| 3 | 243.76 | 5.5 | 1.731674 |  |
| 4 | -343.6939 | 191.6043 | air |  |
| 5 | infinity | 38.3957 | air | aperture stop |
| 6 | infinity | 5 | 1.731674 |  |
| 7 | -32.1509 | 2.1 | air |  |
| 8 | -24.253 | 3 | 1.481913 |  |
| 9 | 28.4 | 3.3 | air |  |
| 10 | 36.3941 | 5 | 1.731674 |  |
| 11 | -44.4537 | 3 | air |  |
| 12 | -60.5452 | 1.5 | 1.72472 |  |
| 13 | 63.36834 | 4.5 | air |  |
| 14 | infinity | 5 | 1.509926 |  |
| 15 | infinity | 3 | air |  |
| 16 | infinity | 10 | 1.509926 |  |
| 17 | infinity | 0 | air |  |
| 18 | infinity | 330.04 | air |  |

The patent prints index and Abbe number for the d line. The indices at 820 nm are those of glasses
of today with these numbers: 1.51633/64.14: S-BSL7, 1.509926; 1.74397/44.85: S-LAM2, 1.731674;
1.48749/70.41: S-FSL5, 1.481913; 1.74335/28.08: dense flint, 1.72472. The dense flint is not in the
catalogs of Ohara; its index is calculated from the same ratio as S-TIH10.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length, whole system |  | 198.24 | mm | 0.072 | printed | text |
| magnification | lateral magnification |  | -2 |  | 0.004 | printed | text |
| bf | paraxial image distance from the last surface |  | 330.04 | mm | 0.5 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers of the surfaces are one less than in the patent, which counts the object plane.
- The plane plates are windows and prisms of the machine.
- The table was read by an AI from the text of the patent and traced before it was taken.
