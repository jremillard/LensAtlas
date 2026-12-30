# Miniature camera lens, 4 elements, 2.84 mm, f/1.39

- lens: US11175478B2/embodiment-3
- source: US11175478B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.84
- f_number: 1.39
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging system
having lenses of −+−+ refractive powers". It has 4 elements and 8 aspheric surfaces. The focal
length is 2.84 mm at f/1.39.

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
- Field: image heights up to 2.12.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6683 | 0.3181 | 1.62 / 23.5 | element 1, asphere |
| 2 | 1.1403 | 0.0875 | air | asphere |
| 3 | 0.7508 | 0.4341 | 1.53 / 55.8 | element 2, asphere |
| 4 | 1.3282 | 0.7086 | air | asphere |
| 5 | 13.0754 | 0.3158 | 1.53 / 55.8 | element 3, asphere |
| 6 | 1.2308 | 0.1495 | air | asphere |
| 7 | 0.7426 | 1.0443 | 1.53 / 55.8 | element 4, asphere |
| 8 | 3.0545 | 0.2054 | air | asphere |
| 9 | infinity | 0.21 | 1.52 / 64.2 |  |
| 10 | infinity | 0.5268 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.9016 | 3.7856E-02 | 1.5889E-01 | -4.0539E-01 | 6.5142E-01 | -6.5584E-01 | 3.606E-01 | -8.485E-02 |
| 2 | -10.2466 | -1.9064E-01 | 4.3132E-01 | -6.9877E-01 | 6.3136E-01 | -2.9098E-01 | 4.8284E-02 | 4.3084E-04 |
| 3 | -2.6754 | -2.6322E-01 | 1.1025E+00 | -2.5797E+00 | 2.9548E+00 | -1.8325E+00 | 5.9999E-01 | -7.927E-02 |
| 4 | -4.475 | 3.666E-01 | -5.0154E-01 | 3.9572E-01 | -7.0166E-01 | 1.043E+00 | -7.0451E-01 | 1.7608E-01 |
| 5 | -99 | -4.7055E-01 | 1.6561E+00 | -3.8323E+00 | 5.1929E+00 | -4.1499E+00 | 1.8E+00 | -3.2979E-01 |
| 6 | -21.1229 | -9.5394E-01 | 2.3517E+00 | -4.3614E+00 | 5.0794E+00 | -3.5016E+00 | 1.3005E+00 | -1.9702E-01 |
| 7 | -5.8176 | -9.1677E-03 | -1.2698E-01 | 9.6855E-02 | -3.0549E-02 | 4.7226E-03 | -3.3517E-04 | 7.8419E-06 |
| 8 | -67.1605 | 2.9397E-01 | -4.4821E-01 | 3.1171E-01 | -1.2933E-01 | 3.1803E-02 | -4.2406E-03 | 2.3491E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.84 | mm | 0.0114 | printed | lens table of Embodiment 3 in text.md |
| f_element1 | focal length of element 1 in air |  | -7.59 | mm | 0.0607 | printed | lens table of Embodiment 3 in text.md |
| f_element2 | focal length of element 2 in air |  | 2.61 | mm | 0.0209 | printed | lens table of Embodiment 3 in text.md |
| f_element3 | focal length of element 3 in air |  | -2.61 | mm | 0.0209 | printed | lens table of Embodiment 3 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.62 | mm | 0.013 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 2.81847),
  `f_element2` (calculated 2.58532), `f_element3` (calculated -2.58747), `f_element4` (calculated
  1.60072). The patent means something else, or the number was misread.
