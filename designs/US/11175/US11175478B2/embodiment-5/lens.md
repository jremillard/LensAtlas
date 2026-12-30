# Miniature camera lens, 4 elements, 2.84 mm, f/1.37

- lens: US11175478B2/embodiment-5
- source: US11175478B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.84
- f_number: 1.37
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging system
having lenses of −+−+ refractive powers". It has 4 elements and 8 aspheric surfaces. The focal
length is 2.84 mm at f/1.37.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: 0.28 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 2.07.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5026 | 0.2871 | 1.62 / 23.5 | element 1, asphere |
| 2 | 1.042 | 0.1092 | air | asphere |
| 3 | 0.7877 | 0.4239 | 1.53 / 55.8 | element 2, asphere |
| 4 | 1.4859 | 0.7277 | air | asphere |
| 5 | -33.144 | 0.3435 | 1.53 / 55.8 | element 3, asphere |
| 6 | 1.3931 | 0.1703 | air | asphere |
| 7 | 0.6651 | 0.8166 | 1.53 / 55.8 | element 4, asphere |
| 8 | 1.9542 | 0.3012 | air | asphere |
| 9 | infinity | 0.21 | 1.52 / 64.2 |  |
| 10 | infinity | 0.6106 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -8.191 | 5.9683E-02 | 1.7068E-01 | -4.2346E-01 | 5.9615E-01 | -6.0392E-01 | 3.745E-01 | -1.0831E-01 |
| 2 | -8.6836 | -2.1376E-01 | 4.4803E-01 | -7.3368E-01 | 6.4665E-01 | -2.9347E-01 | 4.5643E-02 | -2.8687E-04 |
| 3 | -1.5553 | -5.4299E-01 | 1.3536E+00 | -2.7445E+00 | 2.9803E+00 | -1.811E+00 | 6.0041E-01 | -8.2037E-02 |
| 4 | -4.0731 | 2.7617E-01 | -4.4873E-01 | 3.9098E-01 | -7.412E-01 | 1.0577E+00 | -6.8768E-01 | 1.6152E-01 |
| 5 | -99 | -5.0225E-01 | 1.7339E+00 | -3.9157E+00 | 5.1997E+00 | -4.1865E+00 | 1.8853E+00 | -3.6852E-01 |
| 6 | -49.0952 | -1.0429E+00 | 2.4458E+00 | -4.341E+00 | 4.9848E+00 | -3.4907E+00 | 1.3379E+00 | -2.098E-01 |
| 7 | -5.29 | 5.3609E-02 | -1.7358E-01 | 1.1919E-01 | -4.2196E-02 | 9.0643E-03 | -1.1555E-03 | 6.2896E-05 |
| 8 | -0.2187 | 8.0191E-02 | -2.7357E-01 | 2.0542E-01 | -9.0242E-02 | 2.3192E-02 | -3.1556E-03 | 1.6999E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.84 | mm | 0.0114 | printed | lens table of Embodiment 5 in text.md |
| f_element1 | focal length of element 1 in air |  | -7.24 | mm | 0.0579 | printed | lens table of Embodiment 5 in text.md |
| f_element2 | focal length of element 2 in air |  | 2.64 | mm | 0.0211 | printed | lens table of Embodiment 5 in text.md |
| f_element3 | focal length of element 3 in air |  | -2.54 | mm | 0.0203 | printed | lens table of Embodiment 5 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.58 | mm | 0.0126 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 2.81724),
  `f_element2` (calculated 2.61334), `f_element3` (calculated -2.51381), `f_element4` (calculated
  1.56004). The patent means something else, or the number was misread.
