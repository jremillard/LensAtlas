# Wide-angle lens, 12 elements, 20 mm, f/1.854

- lens: US12298593B2/example-9
- source: US12298593B2
- example: Example 9, in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 20
- f_number: 1.854
- half_field_deg: 48.8147
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Nikon from a patent on optical systems with two focusing groups. It has 12
elements and 5 aspheric surfaces. The focal length is 20 mm at f/1.854, with a half field of 48.8147
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d11 | d14 | d15 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 20 | infinity | 1.854 | 48.8147 | 8.0031 | 5.0918 | 7.1424 | 4.173 |
| 2 | not given | 80.5848 | not given | not given | 5.1763 | 7.9186 | 4.7424 | 6.573 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.1539 | 2 | 1.65844 / 50.83 | element 1 |
| 2 | 35 | 1.0023 | air |  |
| 3 | 38 | 1.8 | 1.62291 / 58.3 | element 2 |
| 4 | 17.5155 | 13.7363 | air | asphere |
| 5 | -135.714 | 1.6 | 1.59319 / 67.9 | element 3 |
| 6 | 48.9808 | 6.5355 | air |  |
| 7 | 861.6049 | 2.4809 | 1.62004 / 36.4 | element 4 |
| 8 | 31.3689 | 9 | 1.8515 / 40.78 | element 5 |
| 9 | -150.1624 | 3.1783 | air |  |
| 10 | 40.3712 | 5.2632 | 1.8515 / 40.78 | element 6 |
| 11 | 1025.503 | d11 | air |  |
| 12 | 32.7343 | 4 | 1.49782 / 82.57 | element 7 |
| 13 | -155.0414 | 1.2 | 1.80809 / 22.74 | element 8 |
| 14 | 62.0187 | d14 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | -45.5353 | 2 | 1.860999 / 37.1 | element 9, asphere |
| 17 | -52.3373 | 1.5881 | air | asphere |
| 18 | 60 | 7.331 | 1.49782 / 82.57 | element 10 |
| 19 | -19.2015 | d19 | air |  |
| 20 | -27.0655 | 1.2 | 1.68948 / 31.02 | element 11, asphere |
| 21 | 81.9849 | 1.4246 | air |  |
| 22 | 43.0859 | 4 | 1.882023 / 37.22 | element 12, asphere |
| 23 | -1000 | 17.7393 | air |  |
| 24 | infinity | 1.6 | 1.5168 / 63.88 | filter |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -1 | 1.5213E-05 | -1.37943E-09 | 1.13792E-10 | -3.10899E-13 | 4.9329E-16 |
| 16 | -1 | -3.46585E-05 | 1.35812E-08 | 1.68641E-09 | -1.95052E-11 | 5.9812E-14 |
| 17 | 0 | 2.60772E-06 | 8.97314E-08 | 1.4149E-09 | -1.26537E-11 | 3.519E-14 |
| 20 | 0.5918 | 1.23579E-04 | -8.07461E-07 | 5.37616E-09 | -2.11181E-11 | 3.4821E-14 |
| 22 | 0 | -8.27671E-05 | 4.88811E-07 | -2.91586E-09 | 9.85401E-12 | -1.4168E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20 | mm | 0.08 | printed | lens table of Example 9 in text.md |
| m | magnification | position 2 | -0.1987 |  | 0.002 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2 is the setting for a near object. Its focal length is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
