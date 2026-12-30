# Alignment microscope for an exposure machine, 27x, comparison example

- lens: US7435984B2/table-3
- source: US7435984B2
- example: Table 3, in text.md
- type: microscope system
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -12.412
- magnification: 27.0
- wavelength_um: 0.82
- reading: AI

## Description

An optical system by Canon that finds the alignment marks in a machine for printing computer chips,
with infrared light of 820 nm, from the patent "Imaging optical system and exposure apparatus". The
patent shows it as an example whose focus moves by 1.5 mm when the air is pumped out.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 820 nm; the patent prints only the values for the d line.

## System

- Object at a distance of 97 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.0006.
- Field: not given in the text.
- Image: the last thickness is the printed number, see the notes.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 63.35 | 1.509926 |  |
| 2 | infinity | 50 | air |  |
| 3 | infinity | 5 | 1.595359 |  |
| 4 | 30.0015 | 6 | air |  |
| 5 | 37.6822 | 6 | 1.492247 |  |
| 6 | -77.6918 | 213 | air |  |
| 7 | infinity | 14.9987 | air |  |
| 8 | infinity | 32.1309 | air |  |
| 9 | 80.7154 | 7 | 1.509926 |  |
| 10 | 50.6051 | 5 | air |  |
| 11 | -65.4325 | 6 | 1.492247 |  |
| 12 | -41.2342 | 5 | air |  |
| 13 | 488.9258 | 6 | 1.595389 |  |
| 14 | infinity | 167.0314 | air |  |
| 15 | infinity | 168.6186 | air |  |
| 16 | infinity | 5 | 1.509926 |  |
| 17 | infinity | 50 | air |  |
| 18 | infinity | 10 | 1.509926 |  |
| 19 | infinity | 100 | air |  |
| 20 | infinity | 10 | 1.509926 |  |
| 21 | infinity | 173.5 | air |  |
| 22 | infinity | 61.4669 | air |  |
| 23 | infinity | 24.1926 | air |  |
| 24 | 65.5 | 6 | 1.760624 |  |
| 25 | -65.5 | 1 | air |  |
| 26 | 32.58 | 4 | 1.783239 |  |
| 27 | -47.79 | 1 | air |  |
| 28 | -25 | 5 | 1.760624 |  |
| 29 | -107.5394 | 50.2248 | air |  |

The patent prints index and Abbe number for the d line. The indices at 820 nm are those of glasses
of today with these numbers: 1.51633/64.1: S-BSL7, 1.509926; 1.60311/60.7: S-BSM14, 1.595359;
1.49700/81.6: S-FPL51, 1.492247; 1.60562/43.7: S-BAM4, 1.595389; 1.77250/49.6: S-LAH66, 1.760624;
1.80518/25.4: S-TIH6, 1.783239.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length, whole system |  | -12.412 | mm | 0.002 | printed | text |
| magnification | lateral magnification |  | 27 |  | 0.5 | printed | text |
| bf | paraxial image distance from the last surface |  | 50.2248 | mm | 300 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: d29 (here the thickness of surface 27) is printed 4.0000 and taken as 1.0000.
  With it the focal length is -12.412 as printed, and the second part magnifies 13.5 times; with the
  printed number the focal length is -11.26.
- The last distance d31 is printed 50.2248. The calculated image lies about 350 behind the last
  lens, so the first digit 3 of 350.2248 seems to be lost. The printed number is kept in the table.
- **Doubtful values:** `bf` is printed 50.2248, calculated 347.9 (see above); `magnification` is
  printed 27, calculated 26.6, for the light forms a picture on the way and the last digits of the
  indices count much.
- The numbers of the surfaces are two less than in the patent, which counts the object plane twice.
- The plane plates are windows and prisms of the machine.
- The table was read by an AI from the text of the patent and traced before it was taken.
