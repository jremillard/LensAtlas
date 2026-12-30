# Wide-angle lens, 6 elements, 2.948 mm, f/1.9

- lens: US12650579B2/embodiment-2
- source: US12650579B2
- example: Embodiment 2, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.948
- f_number: 1.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Immervision from a patent on ultra-wide-angle miniature lenses. It has 6
elements and 12 aspheric surfaces. The focal length is 2.948 mm at f/1.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.188 | 0.255 | 1.535 / 56.115 | element 1, asphere |
| 2 | 1.212 | 0.606 | air | asphere |
| 3 | infinity | -0.108 | air |  |
| 4 | 2.736 | 1.013 | 1.535 / 56.115 | element 2, asphere |
| 5 | -2.05 | 0.12 | air | asphere |
| 6 | 4.388 | 0.289 | 1.661 / 20.354 | element 3, asphere |
| 7 | 2.814 | 0.232 | air | asphere |
| 8 | -9.074 | 0.695 | 1.535 / 56.115 | element 4, asphere |
| 9 | 6.644 | 0.128 | air | asphere |
| 10 | 2.886 | 0.59 | 1.535 / 56.115 | element 5, asphere |
| 11 | -2.156 | 0.258 | air | asphere |
| 12 | 2.224 | 0.545 | 1.64 / 23.529 | element 6, asphere |
| 13 | 1.133 | 0.983 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | filter |
| 15 | infinity | 0.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -58.946 | 2.481E-01 | -3.801E-01 | 3.563E-01 | -1.781E-01 | -1.278E-01 | 3.071E-01 | -2.352E-01 | 8.598E-02 | -1.257E-02 |
| 2 | -6.244 | 5.747E-01 | -5.818E-01 | 1.316E+00 | -7.001E+00 | 3.38E+01 | -9.801E+01 | 1.622E+02 | -1.425E+02 | 5.209E+01 |
| 4 | -22.932 | 2.292E-01 | -9.815E-01 | 8.034E+00 | -4.558E+01 | 1.641E+02 | -3.72E+02 | 5.148E+02 | -3.968E+02 | 1.305E+02 |
| 5 | 1.732 | -2.79E-01 | 9.532E-01 | -2.68E+00 | 5.212E+00 | -5.576E+00 | 1.147E+00 | 4.197E+00 | -4.43E+00 | 1.41E+00 |
| 6 | -43.016 | -4.126E-01 | 8.445E-01 | -2.482E+00 | 5.753E+00 | -9.801E+00 | 1.167E+01 | -9.172E+00 | 4.185E+00 | -8.386E-01 |
| 7 | -9.343 | -1.975E-01 | 3.113E-01 | -5.367E-01 | 6.975E-01 | -6.039E-01 | 3.465E-01 | -1.254E-01 | 2.053E-02 | 3.196E-05 |
| 8 | 25.019 | -1.516E-01 | 4.036E-01 | -5.662E-01 | 4.543E-01 | -1.374E-01 | -9.477E-02 | 1.387E-01 | -7.113E-02 | 1.368E-02 |
| 9 | 6.369 | -3.898E-01 | 8.598E-02 | -5.822E-02 | 4.854E-01 | -1.033E+00 | 1.12E+00 | -6.919E-01 | 2.313E-01 | -3.217E-02 |
| 10 | -30.214 | 1.817E-01 | -4.352E-01 | 5.348E-01 | -4.806E-01 | 2.778E-01 | -9.637E-02 | 1.811E-02 | -1.395E-03 | -1.289E-06 |
| 11 | -1.221 | 3.616E-01 | -7.109E-02 | -2.202E-01 | 2.426E-01 | -1.322E-01 | 4.409E-02 | -9.191E-03 | 1.11E-03 | -5.948E-05 |
| 12 | -15.253 | 1.026E-01 | -3.828E-01 | 4.998E-01 | -4.132E-01 | 2.233E-01 | -7.796E-02 | 1.669E-02 | -1.973E-03 | 9.789E-05 |
| 13 | -1.41 | -2.493E-01 | 1.41E-01 | -6.116E-02 | 1.866E-02 | -3.867E-03 | 5.162E-04 | -4.098E-05 | 1.656E-06 | -2.205E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.948 | mm | 0.0138 | printed | lens table of Embodiment 2 in text.md |
| f_e1 | focal length of element 1 |  | -3.814 | mm | 0.038 | printed | table 12 |
| f_e2 | focal length of element 2 |  | 2.357 | mm | 0.024 | printed | table 12 |
| f_e3 | focal length of element 3 |  | -12.687 | mm | 0.127 | printed | table 12 |
| f_e4 | focal length of element 4 |  | -7.035 | mm | 0.07 | printed | table 12 |
| f_e5 | focal length of element 5 |  | 2.397 | mm | 0.024 | printed | table 12 |
| f_e6 | focal length of element 6 |  | -4.459 | mm | 0.045 | printed | table 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives no field angle for the single embodiments.
- The table was read by an AI from the text of the patent and traced before it was taken.
