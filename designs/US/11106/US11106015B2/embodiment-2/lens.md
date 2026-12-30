# Miniature camera lens, 6 elements, 3.901 mm, f/2.1

- lens: US11106015B2/embodiment-2
- source: US11106015B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.901
- f_number: 2.1
- half_field_deg: 36.535
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
comprising six lenses of −+++−− or −++++− refractive powers". It has 6 elements and 12 aspheric
surfaces. The focal length is 3.901 mm at f/2.1, with a half field of 36.535 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.12 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.535 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.634 | 0.215 | 1.9229 / 18.9 | element 1, asphere |
| 2 | 1.195 | 0.035 | air | asphere |
| 3 | 1.262 | 0.601 | 1.5352 / 56.09 | element 2, asphere |
| 4 | 16.87 | 0.148 | air | asphere |
| 5 | 1.849 | 0.225 | 1.6397 / 23.53 | element 3, asphere |
| 6 | 1.962 | 0.428 | air | asphere |
| 7 | -5.05 | 0.301 | 1.5352 / 56.09 | element 4, asphere |
| 8 | -3.072 | 0.44 | air | asphere |
| 9 | -1.208 | 0.282 | 1.8929 / 20.36 | element 5, asphere |
| 10 | -1.325 | 0.035 | air | asphere |
| 11 | 2.515 | 0.857 | 1.5352 / 56.09 | element 6, asphere |
| 12 | 1.321 | 0.824 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.1614 | -1.3433E-01 | 6.4058E-02 | -7.1942E-02 | 7.5638E-03 | -3.0656E-03 | 6.329E-02 | -4.5443E-02 |
| 2 | -2.8248 | -1.598E-01 | 1.7109E-01 | -9.4693E-02 | -1.9475E-01 | 1.6135E-01 | 1.899E-01 | -1.7669E-01 |
| 3 | 0.15105 | -2.5304E-01 | 2.9118E-01 | -1.3303E-01 | -2.3293E-01 | 1.2045E-01 | 2.733E-01 | -2.3485E-01 |
| 4 | -0.6 | -1.5113E-01 | 2.4563E-01 | -1.6894E-01 | -2.2554E-02 | 5.3327E-02 | -2.478E-02 | -3.2232E-03 |
| 5 | -3.6329 | -1.9197E-01 | 4.3729E-02 | 1.4645E-02 | -1.1157E-02 | -1.3992E-01 | -7.2656E-02 | 2.2637E-01 |
| 6 | -3.0323 | -1.0909E-01 | -7.3498E-02 | 6.5503E-02 | 7.691E-02 | -1.2357E-01 | -2.7444E-01 | 3.4539E-01 |
| 7 | 0 | -1.0968E-01 | 1.062E-02 | -3.4272E-02 | 9.3124E-02 | -5.465E-02 | -3.0712E-02 | -1.8722E-02 |
| 8 | 5.6859 | -9.4596E-02 | 3.3193E-02 | 2.4033E-02 | -3.5259E-03 | 3.163E-02 | 3.2044E-02 | -3.8309E-02 |
| 9 | -5.5099 | -1.3027E-01 | -3.011E-02 | -4.6012E-02 | -3.9125E-03 | 4.272E-03 | 2.902E-03 | 6.4919E-03 |
| 10 | -4.2347 | -2.5564E-02 | -5.0131E-02 | -1.2635E-03 | 1.9813E-03 | 1.177E-03 | 5.3233E-04 | 4.006E-04 |
| 11 | -0.17863 | -3.1871E-02 | 1.7342E-02 | -2.5723E-04 | -1.4633E-04 | -1.2429E-05 | -5.9244E-07 | 5.5312E-07 |
| 12 | -6.6314 | -4.0322E-02 | 8.6263E-03 | -1.2933E-03 | 6.023E-05 | 7.4259E-07 | 4.7274E-07 | -6.5124E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.901 | mm | 0.0156 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: the aspheric terms.** With the printed numbers rays do not meet in a sharp point at
  the printed F-number. One of the terms is probably misprinted, but no single change was proven.
  The numbers are as printed.
