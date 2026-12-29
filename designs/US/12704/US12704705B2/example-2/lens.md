# Microscope objective, 16 elements, 3 mm, NA 1.25

- lens: US12704705B2/example-2
- source: US12704705B2
- example: Example 2
- type: microscope objective
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3
- numerical_aperture: 1.25
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by KYOCERA SOC Corporation from the patent "Microscope objective and
microscope observation system". It has 16 elements with spherical surfaces only. The focal length is
3 mm, the numerical aperture on the side of the specimen 1.25. It is an immersion objective. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture.
- Field: image heights up to 0.055.
- Specimen at the printed distance, the last thickness.

| position | focal length | d5 | d8 | d15 | d26 | d27 |
|---|---|---|---|---|---|---|
| 1 | 3 | 2.5 | 3 | 1 | 0.4962 | 1.5 |
| 2 | not given | 1.5 | 4 | 1 | 0.4964 | 1.5 |
| 3 | not given | 2 | 3.5 | 1.07 | 0.4766 | 1.52 |

The other spaces are the same at every position.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.036377 | 4 | 1.808095 / 22.76 | element 1, S-NPH1W |
| 2 | 18.73297 | 1.2 | 1.882997 / 40.77 | element 2, S-LAH58 |
| 3 | 3.811779 | d5 | air |  |
| 4 | infinity | 1 | 1.740999 / 52.64 | element 3, S-LAL61 |
| 5 | -50 | 1 | 1.740769 / 27.79 | element 4, S-TIH13 |
| 6 | infinity | d8 | air |  |
| 7 | -5.539968 | 1.2 | 1.613397 / 44.27 | element 5, S-NBM51 |
| 8 | 10.092859 | 6 | 1.59522 / 67.74 | element 6, S-FPM2 |
| 9 | -7.156434 | 0.3 | air |  |
| 10 | 327.493179 | 4 | 1.433849 / 95 | element 7, CAF2 |
| 11 | -7.854974 | 1.2 | 1.613397 / 44.27 | element 8, S-NBM51 |
| 12 | 9.616101 | 5 | 1.433849 / 95 | element 9, CAF2 |
| 13 | -22.499656 | d15 | air |  |
| 14 | 13.49209 | 6 | 1.433849 / 95 | element 10, CAF2 |
| 15 | -15.888563 | 1.2 | 1.654115 / 39.68 | element 11, S-NBH5 |
| 16 | 11.224524 | 6 | 1.59522 / 67.74 | element 12, S-FPM2 |
| 17 | -46.482324 | 0.3 | air |  |
| 18 | 19.625396 | 3 | 1.772499 / 49.6 | element 13, S-LAH66 |
| 19 | 80.672096 | 0.3 | air |  |
| 20 | 9.862183 | 3 | 1.882997 / 40.77 | element 14, S-LAH58 |
| 21 | 17.250345 | 0.3 | air |  |
| 22 | 5.775999 | 4 | 1.882997 / 40.77 | element 15, S-LAH58 |
| 23 | 10.777172 | 0.6084 | 1.45846 / 67.82 | element 16, fused silica |
| 24 | infinity | d26 | 1.43906 / 55.5 | immersion liquid A |
| 25 | infinity | d27 | 1.59048 / 30.9 | polystyrene, index assumed, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints glass names. The indices are those of the maker's catalog at the d line. Index
  and Abbe number of the immersion liquid are as printed. The index of polystyrene is an assumed
  1.59048, that of fused silica 1.45846.
- At the second and third setting the patent uses another liquid with the same index and a different
  dispersion, and at the third a thicker plate. The focal length is printed only once, for the first
  setting.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- The patent prints a field of view Y of 0.055, read as the height on the specimen in mm.
