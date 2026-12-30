# Folded phone camera lens, 5 elements, 7.97 mm, f/2.148

- lens: US12078868B2/example-10
- source: US12078868B2
- example: Example 10, in text.md
- type: folded phone camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.97
- f_number: 2.148
- half_field_deg: 20.18
- wavelength_um: 0.5876
- reading: AI

## Description

A folded phone camera lens by Corephotonics Ltd. from the patent "Folded camera lens designs". It
has 5 elements and ten aspheric surfaces. The focal length is 7.97 mm at f/2.148, with a half field
of 20.18 degrees. A mirror in front of it turns the light by 90 degrees, so that the lens lies flat
in the phone.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.88 behind surface 1, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.18 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.271 | 1.127 | 1.67 / 54.96 | element 1, asphere |
| 2 | 11.822 | 0.06 | air | asphere |
| 3 | 14.756 | 0.27 | 1.64 / 23.52 | element 2, asphere |
| 4 | 2.728 | 0.974 | air | asphere |
| 5 | 3.713 | 0.416 | 1.64 / 23.52 | element 3, asphere |
| 6 | 3.524 | 0.764 | air | asphere |
| 7 | -5.301 | 0.338 | 1.64 / 23.52 | element 4, asphere |
| 8 | -4.321 | 0.212 | air | asphere |
| 9 | 4.327 | 0.352 | 1.53 / 55.66 | element 5, asphere |
| 10 | 3.771 | 2.656 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.16 | plate |
| 12 | infinity | 0.401 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.979e-07 | 4.421E-05 | -2.009E-04 | -1.152E-04 | -6.051E-10 | 0 | 0 | 0 |
| 2 | 2.41 | 6.027E-03 | -1.244E-03 | -5.38E-08 | 0 | 0 | 0 | 0 |
| 3 | 13.805 | 2E-02 | 7.012E-04 | -1.081E-03 | -6.297E-08 | 0 | 0 | 0 |
| 4 | 0.002902 | 2.4E-02 | 1.1E-02 | 4.241E-04 | -9.114E-08 | 0 | 0 | 0 |
| 5 | -2.868 | -2.2E-02 | 8.939E-03 | 2.2E-03 | -1.002E-06 | 0 | 0 | 0 |
| 6 | -8.486 | -1.2E-02 | 6.756E-03 | -2.299E-03 | 1.314E-03 | 1.758E-04 | -1.03E-05 | 0 |
| 7 | 2.743 | -1.7E-02 | 5.3E-02 | -4.4E-02 | 7.968E-03 | -1.599E-03 | 6.117E-04 | 7.436E-09 |
| 8 | 2.578 | -8.6E-02 | 1.59E-01 | -1.17E-01 | 4.1E-02 | -9.09E-03 | 1.28E-03 | 2.793E-07 |
| 9 | -9.755 | -2.52E-01 | 1.82E-01 | -8.4E-02 | 1.6E-02 | -6.759E-04 | -1.94E-06 | 0 |
| 10 | -6.534 | -1.75E-01 | 9.5E-02 | -4E-02 | 8.597E-03 | -7.751E-04 | -8.16E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.97 | mm | 0.11 | printed | tables 28 to 30 of text.md |
| f_element1 | focal length of element 1 in air |  | 3.986 | mm | 0.0319 | printed | tables 28 to 30 of text.md |
| f_element2 | focal length of element 2 in air |  | -5.312 | mm | 0.0425 | printed | tables 28 to 30 of text.md |
| f_element4 | focal length of element 4 in air |  | 32.416 | mm | 0.259 | printed | tables 28 to 30 of text.md |
| ttl | distance from surface 1 to the image |  | 7.78 | mm | 0.02 | printed | table 28 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the table gives 8.066 mm and the patent prints 7.97. The indices are printed with
  two decimals only; the printed focal length of the first lens (3.986 mm) belongs to an index of
  about 1.673.
- Stop: the table marks no stop. The patent prints the ratio of the distance from the stop to
  surface 3 and the total length, 0.039. That puts the stop 0.88 mm behind the vertex of surface 1.
- Half field: calculated from half of the sensor diagonal, 2.93 mm, and the focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
