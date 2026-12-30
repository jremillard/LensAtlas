# Camera lens, 6 elements, 9.938 mm

- lens: US9465201B2/example-8
- source: US9465201B2
- example: Example 8, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.938
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 4 aspheric surfaces. The focal length is 9.938 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.3262 | 1.7 | 1.48749 / 70.2 | element 1 |
| 2 | 5.9829 | 1.82 | air |  |
| 3 | 6.3432 | 2.48 | 1.8209 / 42.71 | element 2, asphere |
| 4 | -33.9182 | 0.2 | air | asphere |
| 5 | infinity | 1.66 | air | stop |
| 6 | -7.1695 | 0.78 | 2.0017 / 20.6 | element 3 |
| 7 | 16.3298 | 0.98 | air |  |
| 8 | 40.6295 | 2.51 | 1.694 / 56.3 | element 4, asphere |
| 9 | -8.992 | 0.2 | air | asphere |
| 10 | 10.2937 | 2.47 | 1.883 / 40.8 | element 5 |
| 11 | -19.6962 | 1.65 | air |  |
| 12 | -7.0512 | 0.8 | 1.56732 / 42.8 | element 6 |
| 13 | -356.0912 | 3.89 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.1500054 | -3.836086E-04 | 8.4376147E-04 | -5.1202252E-04 | -6.8070386E-04 | 9.4268729E-04 | -4.7718358E-04 | 1.1237317E-04 |
| 4 | 9.0287086 | -1.368488E-03 | 2.7447888E-03 | -1.4286606E-03 | -1.0061391E-03 | 1.4494234E-03 | -6.7674757E-04 | 1.4403702E-04 |
| 8 | -6.8142099 | -1.4858321E-04 | 1.7047379E-03 | -7.2343319E-04 | -2.6595167E-04 | 9.0171619E-04 | -5.7592198E-04 | 1.5068459E-04 |
| 9 | -1.0246565 | -5.8254017E-04 | 2.1750344E-03 | -5.2533781E-04 | -1.4058839E-03 | 1.5614806E-03 | -6.6922167E-04 | 1.3349091E-04 |

| surface | A10 |
|---|---|
| 3 | -1.0497053E-05 |
| 4 | -1.2100524E-05 |
| 8 | -1.4497249E-05 |
| 9 | -1.0322689E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.938 | mm | 0.0398 | printed | lens table of Example 8 in text.md |
| f_element1 | focal length of element 1 in air |  | -19.65 | mm | 0.157 | printed | lens table of Example 8 in text.md |
| f_element3 | focal length of element 3 in air |  | -4.837 | mm | 0.0387 | printed | lens table of Example 8 in text.md |
| f_element6 | focal length of element 6 in air |  | -12.621 | mm | 0.101 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element3` (calculated
  -4.89241). The patent means something else, or the number was misread.
