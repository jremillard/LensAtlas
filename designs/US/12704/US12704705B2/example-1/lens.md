# Microscope objective, 17 elements, 3 mm, NA 1.2

- lens: US12704705B2/example-1
- source: US12704705B2
- example: Example 1
- type: microscope objective
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3
- numerical_aperture: 1.2
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by KYOCERA SOC Corporation from the patent "Microscope objective and
microscope observation system". It has 17 elements with spherical surfaces only. The focal length is
3 mm, the numerical aperture on the side of the specimen 1.2. It is an immersion objective. The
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
- Field: image heights up to 0.05.
- Specimen at the printed distance, the last thickness.

| position | focal length | d7 | d10 | d13 | d20 | d28 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 3 | 8 | 5 | 1.5 | 1.5 | 0.2998 | 1.5 |
| 2 | not given | 8.15 | 4.85 | 1.5 | 1.5 | 0.2998 | 1.5 |
| 3 | not given | 7.95 | 5.05 | 1.1 | 1.9 | 0.2587 | 1.55 |

The other spaces are the same at every position.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.030925 | 3 | 1.808095 / 22.76 | element 1, S-NPH1W |
| 2 | 8.191009 | 2 | 1.658441 / 50.88 | element 2, S-BSM25 |
| 3 | 4.548629 | 2 | air |  |
| 4 | -6.384699 | 3 | 1.834 / 37.16 | element 3, S-LAH60 |
| 5 | -35.074601 | d7 | air |  |
| 6 | infinity | 1.5 | 1.740769 / 27.79 | element 4, S-TIH13 |
| 7 | -30 | 1.5 | 1.740999 / 52.64 | element 5, S-LAL61 |
| 8 | infinity | d10 | air |  |
| 9 | -103.701768 | 1 | 1.749504 / 35.33 | element 6, S-NBH51 |
| 10 | 66.391333 | 4 | 1.433849 / 95 | element 7, CAF2 |
| 11 | -14.754377 | d13 | air |  |
| 12 | 81.574927 | 5 | 1.433849 / 95 | element 8, CAF2 |
| 13 | -12.066221 | 1 | 1.654115 / 39.68 | element 9, S-NBH5 |
| 14 | -38.717649 | 0.3 | air |  |
| 15 | 19.406258 | 5 | 1.433849 / 95 | element 10, CAF2 |
| 16 | -20.266939 | 1 | 1.613397 / 44.27 | element 11, S-NBM51 |
| 17 | 12.458859 | 5 | 1.433849 / 95 | element 12, CAF2 |
| 18 | -65.806008 | d20 | air |  |
| 19 | 13.730482 | 6 | 1.433849 / 95 | element 13, CAF2 |
| 20 | -22.556592 | 1 | 1.595509 / 39.24 | element 14, S-TIM8 |
| 21 | -40.827426 | 0.3 | air |  |
| 22 | 8.164684 | 3.5 | 1.834 / 37.16 | element 15, S-LAH60 |
| 23 | 9.252856 | 0.3 | air |  |
| 24 | 5.444674 | 4 | 1.882997 / 40.77 | element 16, S-LAH58 |
| 25 | 6.4851 | 0.7484 | 1.45846 / 67.82 | element 17, fused silica |
| 26 | infinity | d28 | 1.43906 / 55.5 | immersion liquid A |
| 27 | infinity | d29 | 1.59048 / 30.9 | polystyrene, index assumed, to the specimen |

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
- The patent prints a field of view Y of 0.05, read as the height on the specimen in mm.
