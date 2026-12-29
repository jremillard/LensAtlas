# Catadioptric microscope objective, 13 elements, 2 mm, NA 0.85

- lens: US12817153B2/table-1
- source: US12817153B2
- example: Table 1
- type: microscope objective
- elements: 13
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- numerical_aperture: 0.85
- wavelength_um: 0.266
- reading: AI

## Description

A catadioptric microscope objective by KYOCERA SOC Corporation from the patent "Catadioptric
objective lens". It has 13 elements, mirrors and lenses together. The light passes some lenses more
than once, and every pass is a row of the table. The focal length is 2 mm, the numerical aperture on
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
- Stop: -2.8162 in front of surface 1. The patent has a plane there. That it is the stop is a guess.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.4013.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.7093 | 1 | 1.499683 | element 1, fused silica |
| 2 | -21.8659 | 0.5 | air |  |
| 3 | -4.0552 | 1.25 | 1.499683 | element 2, fused silica |
| 4 | -3.5915 | 0.3 | air |  |
| 5 | 22.6886 | 2 | 1.499683 | element 3, fused silica |
| 6 | -22.0537 | 1.5 | air |  |
| 7 | -2.681 | 1.25 | 1.499683 | element 4, fused silica |
| 8 | -5.3725 | 1.5 | air |  |
| 9 | -5 | 1 | 1.499683 | element 5, fused silica |
| 10 | 188.3262 | 45.9326 | air |  |
| 11 | -65.1573 | -44.9326 | mirror | element 10 |
| 12 | -464.8665 | 45.871 | mirror | element 11 |
| 13 | infinity | 16.5059 | air |  |
| 14 | 9.2026 | -15.3777 | mirror | element 12 |
| 15 | 24.0983 | 15.3777 | mirror | element 13 |
| 16 | infinity | 0.75 | air |  |
| 17 | 24.3753 | 1.5 | 1.499683 | element 6, fused silica |
| 18 | 9.8029 | 1.5 | air |  |
| 19 | 10.6669 | 3 | 1.499683 | element 7, fused silica |
| 20 | 13.7748 | 0.3 | air |  |
| 21 | 6.556 | 3 | 1.499683 | element 8, fused silica |
| 22 | 6.9939 | 0.3 | air |  |
| 23 | 5.1001 | 3 | 1.499683 | element 9, fused silica |
| 24 | 7.4942 | 2.8365 | air | to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.051 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 2.8365 | mm | 0.0113 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is printed with a minus sign. Its absolute value is compared.
- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- The table of the patent starts with two planes: surface 1, and surface 2 at 2.8162 behind it. From
  there it goes back by the same distance to the first lens. Optical programs write a pupil inside
  the lens that way. The patent does not name the plane.
