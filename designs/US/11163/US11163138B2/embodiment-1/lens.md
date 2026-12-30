# Camera lens, 6 elements, 3.607 mm, f/2.2

- lens: US11163138B2/embodiment-1
- source: US11163138B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.607
- f_number: 2.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens comprising six
lenses of −+++−+ refractive powers". It has 6 elements and 12 aspheric surfaces. The focal length is
3.607 mm at f/2.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.837 | 0.215 | 1.6713 / 19.24 | element 1, asphere |
| 2 | 1.266 | 0.039 | air | asphere |
| 3 | 1.391 | 0.558 | 1.5445 / 55.99 | element 2, asphere |
| 4 | 7.4 | 0.134 | air | asphere |
| 5 | 1.966 | 0.23 | 1.618 / 63.33 | element 3, asphere |
| 6 | 2.509 | 0.399 | air | asphere |
| 7 | -4.131 | 0.34 | 1.702 / 40.1 | element 4, asphere |
| 8 | -2.34 | 0.443 | air | asphere |
| 9 | -0.773 | 0.23 | 1.6713 / 19.24 | element 5, asphere |
| 10 | -1.053 | 0.035 | air | asphere |
| 11 | 1.673 | 0.963 | 1.5352 / 56.09 | element 6, asphere |
| 12 | 1.407 | 0.803 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0172 | -0.1161 | 0.061953 | -0.059419 | -0.010451 | 0.011228 | 0.076916 | -0.061399 |
| 2 | -2.9793 | -0.1377 | 0.20627 | -0.11117 | -0.34104 | 0.22231 | 0.64937 | -0.5737 |
| 3 | 0.38781 | -0.24183 | 0.21099 | -0.24394 | -0.13966 | 0.15473 | 0.1801 | -0.20454 |
| 4 | -0.035 | -0.12486 | 0.0018057 | 0.036603 | 0.0047431 | -0.083026 | -0.081279 | 0.1573 |
| 5 | -3.7654 | -0.18772 | 0.020436 | -0.052064 | 0.063074 | 0.04115 | -0.10773 | 0.099649 |
| 6 | -0.17793 | -0.03943 | -0.10635 | 0.03683 | 0.10002 | -0.047337 | -0.12302 | 0.10129 |
| 7 | 0 | -0.14283 | 0.02272 | -0.027759 | -0.012495 | 0.044146 | 0.055227 | -0.06914 |
| 8 | 2.3969 | -0.1041 | 0.034238 | 0.02267 | 0.0079013 | 0.016614 | 0.0083736 | 5.6824E-04 |
| 9 | -4.2242 | -0.064302 | -0.011553 | -0.012181 | 0.0076438 | 0.0019104 | -0.0031099 | -8.8985E-04 |
| 10 | -4.3095 | 0.0062402 | -0.0257 | 0.001306 | 0.0020496 | 7.2333E-04 | 3.9067E-04 | -2.143E-04 |
| 11 | -0.13702 | -0.10639 | 0.017746 | 3.6117E-04 | -5.524E-05 | -7.4549E-06 | -9.8526E-06 | 1.2944E-06 |
| 12 | -6.2383 | -0.0450763 | 0.0091297 | -0.0014997 | 9.1627E-05 | -7.3201E-07 | -1.5255E-07 | -7.1336E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.607 | mm | 0.0144 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
- The aspheric table was missing here and was added from the text of the patent. Rays don't focus
  well with the printed numbers. The numbers are as in the text. The text prints -4.50763-02, read
  as -4.50763E-02.
