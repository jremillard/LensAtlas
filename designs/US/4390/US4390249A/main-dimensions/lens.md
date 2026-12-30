# Galilean telescope for spectacles, 2.1x, 30 degrees

- lens: US4390249A/main-dimensions
- source: US4390249A
- example: Main dimensions of the system of Fig. 2, in text.md
- type: telescope
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: AI

## Description

A small telescope of four lenses that is worn like spectacles by people with weak sight, by M. M.
Rusinov and others. Two positive menisci stand in front. The eyepiece is a thick cemented meniscus
whose glasses bend light alike but spread colors differently, which removes the color fringes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it.
- Half field: 15 degrees.
- No image: the light leaves the telescope nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.93 | 4 | 1.613 |  |
| 2 | 105.2 | 0.1 | air |  |
| 3 | 34.51 | 4 | 1.613 |  |
| 4 | 67.92 | 13.1 | air |  |
| 5 | 15.101 | 3.6 | 1.7424/50.4 |  |
| 6 | 100 | 4.49 | 1.7398/28.16 |  |
| 7 | 7.015 | 15 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification |  | 2.1 |  | 0.0084 | printed | text.md: magnification provided by the optical system |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated: magnification 2.105, the light reaches the eye with +0.11 diopters.
- The gap between the first two lenses is not given as a number; the text says "not more than 0.1
  mm". 0.1 mm is used here.
- The eye distance is not printed. 15 mm is used here.
- The Abbe number of the first two lenses is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
