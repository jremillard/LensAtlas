# Catadioptric microscope objective, 14 elements, 4 mm, NA 0.85

- lens: US12817153B2/table-3
- source: US12817153B2
- example: Table 3
- type: microscope objective
- elements: 14
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- numerical_aperture: 0.85
- wavelength_um: 0.266
- reading: AI

## Description

A catadioptric microscope objective by KYOCERA SOC Corporation from the patent "Catadioptric
objective lens". It has 14 elements, mirrors and lenses together. The light passes some lenses more
than once, and every pass is a row of the table. The focal length is 4 mm, the numerical aperture on
the side of the specimen 0.85.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along the axis. After a mirror the light runs the
  other way, so thicknesses are negative until the next mirror. The material after a mirror is the
  one before it.
- Refractive index is at the wavelength 266 nm.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: -11.4599 in front of surface 1. The patent has a plane there. That it is the stop is a guess.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 6.7994.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.3275 | 1.5 | 1.462093 | element 1, CaF2 |
| 2 | 21.7583 | 0.3 | air |  |
| 3 | 9.798 | 2 | 1.462093 | element 2, CaF2 |
| 4 | 166.5108 | 0.3 | air |  |
| 5 | 11.0026 | 1.5 | 1.462093 | element 3, CaF2 |
| 6 | 5.3258 | 1 | air |  |
| 7 | 9.4444 | 2 | 1.462093 | element 4, CaF2 |
| 8 | -297.114 | 1 | air |  |
| 9 | -12.9923 | 2 | 1.462093 | element 5, CaF2 |
| 10 | 7.5526 | 3.5 | air |  |
| 11 | infinity | 44.2298 | air |  |
| 12 | -93.4493 | 2 | 1.462093 | element 6, CaF2 |
| 13 | -100.792 | -2 | mirror | element 6, CaF2 |
| 14 | -93.4493 | -44.2298 | air |  |
| 15 | 117.0665 | -2 | 1.462093 | element 7, CaF2 |
| 16 | 119.3819 | 2 | mirror | element 7, CaF2 |
| 17 | 117.0665 | 44.2298 | air |  |
| 18 | infinity | 3 | air |  |
| 19 | -4.5866 | 2 | 1.462093 | element 8, CaF2 |
| 20 | -4.8592 | 0.3 | air |  |
| 21 | 29.7879 | 5 | 1.462093 | element 9, CaF2 |
| 22 | 25.1555 | 3.7361 | air |  |
| 23 | 27.5887 | 11.1545 | 1.462093 | element 10, CaF2 |
| 24 | 10.3315 | -11.1545 | mirror | element 10, CaF2 |
| 25 | 27.5887 | -3.7361 | air |  |
| 26 | 25.1555 | -5 | 1.462093 | element 9, CaF2 |
| 27 | 29.7879 | 5 | mirror | element 9, CaF2 |
| 28 | 25.1555 | 3.7361 | air |  |
| 29 | 27.5887 | 11.1545 | 1.462093 | element 11, CaF2 |
| 30 | infinity | 1 | 1.462093 | element 12, CaF2 |
| 31 | 59.663 | 1.2952 | air |  |
| 32 | 68.9668 | 2.9583 | 1.462093 | element 13, CaF2 |
| 33 | 23.8908 | 0.3 | air |  |
| 34 | 11.4319 | 6 | 1.462093 | element 14, CaF2 |
| 35 | 20.2442 | 6.7534 | air | to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.051 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 6.7534 | mm | 0.027 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is printed with a minus sign. Its absolute value is compared.
- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- The table of the patent starts with two planes: surface 1, and surface 2 at 11.4599 behind it.
  From there it goes back by the same distance to the first lens. Optical programs write a pupil
  inside the lens that way. The patent does not name the plane.
