# Miniature camera lens, 4 elements, 2.84 mm, f/1.58

- lens: US11175478B2/embodiment-4
- source: US11175478B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.84
- f_number: 1.58
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging system
having lenses of −+−+ refractive powers". It has 4 elements and 8 aspheric surfaces. The focal
length is 2.84 mm at f/1.58.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: 0.25 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 2.08.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6084 | 0.3224 | 1.62 / 23.5 | element 1, asphere |
| 2 | 1.065 | 0.0807 | air | asphere |
| 3 | 0.7291 | 0.4325 | 1.53 / 55.8 | element 2, asphere |
| 4 | 1.3465 | 0.634 | air | asphere |
| 5 | -15.1732 | 0.3427 | 1.53 / 55.8 | element 3, asphere |
| 6 | 1.3865 | 0.1296 | air | asphere |
| 7 | 0.7259 | 1.1003 | 1.53 / 55.8 | element 4, asphere |
| 8 | 3.0589 | 0.1951 | air | asphere |
| 9 | infinity | 0.21 | 1.52 / 64.2 |  |
| 10 | infinity | 0.5526 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.9792 | 5.7656E-02 | 1.5492E-01 | -4.0843E-01 | 6.6156E-01 | -6.5882E-01 | 3.5846E-01 | -8.2564E-02 |
| 2 | -10.3637 | -2.1118E-01 | 4.6538E-01 | -7.0407E-01 | 6.2204E-01 | -2.9083E-01 | 5.4097E-02 | -1.0185E-03 |
| 3 | -3.0094 | -2.5016E-01 | 1.0871E+00 | -2.5703E+00 | 2.942E+00 | -1.8363E+00 | 6.0013E-01 | -7.5577E-02 |
| 4 | -3.3591 | 3.3201E-01 | -5.0064E-01 | 4.5997E-01 | -7.5772E-01 | 1.0476E+00 | -7.0874E-01 | 1.8106E-01 |
| 5 | -99 | -4.1099E-01 | 1.5485E+00 | -3.8067E+00 | 5.2501E+00 | -4.1148E+00 | 1.8013E+00 | -3.6118E-01 |
| 6 | -50.1724 | -1.0543E+00 | 2.4389E+00 | -4.3901E+00 | 5.0355E+00 | -3.4278E+00 | 1.3028E+00 | -2.13E-01 |
| 7 | -7.8387 | -4.8643E-02 | -1.964E-01 | 2.4119E-01 | -1.2941E-01 | 3.8928E-02 | -6.5604E-03 | 4.751E-04 |
| 8 | -14.2896 | 1.1913E-01 | -2.3973E-01 | 1.4747E-01 | -4.6378E-02 | 6.3258E-03 | 7.1637E-05 | -7.6071E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.84 | mm | 0.0114 | printed | lens table of Embodiment 4 in text.md |
| f_element1 | focal length of element 1 in air |  | -6.61 | mm | 0.0529 | printed | lens table of Embodiment 4 in text.md |
| f_element2 | focal length of element 2 in air |  | 2.44 | mm | 0.0195 | printed | lens table of Embodiment 4 in text.md |
| f_element3 | focal length of element 3 in air |  | -2.4 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.56 | mm | 0.0125 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 2.81781),
  `f_element2` (calculated 2.41433), `f_element4` (calculated 1.54359). The patent means something
  else, or the number was misread.
