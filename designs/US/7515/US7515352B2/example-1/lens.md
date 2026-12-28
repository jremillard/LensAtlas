# Zoom lens, 13 elements, 6.51 to 30.72 mm, f/3.67 to 4.55

- lens: US7515352B2/example-1
- source: US7515352B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.51 to 30.72
- f_number: 3.67 to 4.55
- half_field_deg: 31.67 to 6.83
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system and optical device using
thereof". It has 13 elements and 4 aspheric surfaces. The focal length is 6.51 to 30.72 mm at f/3.67
to 4.55, with a half field of 31.67 to 6.83 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d15 | d21 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 6.51 | 3.67 | 31.67 | 1.19992 | 12.2864 | 8.98726 | 2.98109 |
| 2 | 18.81 | 4.68 | 11.11 | 8.623 | 4.86332 | 3.47774 | 8.49052 |
| 3 | 30.72 | 4.55 | 6.83 | 12.28629 | 1.19995 | 3.98915 | 7.97915 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.0078 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 11.92 | 3 | air |  |
| 3 | infinity | 6 | 1.804 / 46.57 |  |
| 4 | infinity | 0 | 1.804 / 46.57 |  |
| 5 | infinity | 6 | 1.804 / 46.57 |  |
| 6 | infinity | 0.2 | air |  |
| 7 | 172.9183 | 2.1 | 1.62263 / 58.19 | element 2 |
| 8 | -21.5758 | 0.2 | air | asphere |
| 9 | 16.2691 | 2.2 | 1.49782 / 82.56 | element 3 |
| 10 | -78.0069 | d10 | air |  |
| 11 | -29.6692 | 0.8 | 1.8208 / 42.71 | element 4 |
| 12 | 9.2335 | 1.15 | air | asphere |
| 13 | -9.3606 | 0.8 | 1.754998 / 52.32 | element 5 |
| 14 | 10.527 | 1.8 | 1.84666 / 23.78 | element 6 |
| 15 | -21.0946 | d15 | air |  |
| 16 | infinity | 0.2 | air | stop |
| 17 | 7.5249 | 2.2 | 1.62263 / 58.19 | element 7 |
| 18 | -33.6584 | 0.2 | air | asphere |
| 19 | 7.1581 | 2.3 | 1.603001 / 65.44 | element 8 |
| 20 | -8.4228 | 0.8 | 1.882997 / 40.76 | element 9 |
| 21 | 5.4883 | d21 | air |  |
| 22 | 7.4598 | 2.7 | 1.51633 / 64.06 | element 10 |
| 23 | -19.5058 | 0.2 | air | asphere |
| 24 | 10.6948 | 2.8 | 1.49782 / 82.56 | element 11 |
| 25 | -7.0556 | 0.8 | 1.882997 / 40.76 | element 12 |
| 26 | 7.1661 | 0.9 | air |  |
| 27 | 8.2394 | 1.8 | 1.48749 / 70.23 | element 13 |
| 28 | 541.6317 | d28 | air |  |
| 29 | infinity | 1.65 | 1.54437 / 70.51 |  |
| 30 | infinity | 0.5 | air |  |
| 31 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 32 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 1.9632 | 1.5523E-05 | -6.5124E-09 | 2.1823E-09 | -3.2458E-11 |
| 12 | -3.1186 | 4.0357E-04 | -1.3338E-06 | 0 | 0 |
| 18 | -13.3215 | 5.929E-05 | -7.1222E-07 | -8.6953E-08 | 0 |
| 23 | -70.5236 | -1.0221E-03 | 7.4326E-05 | -3.6168E-06 | 7.4998E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.51 | mm | 0.026 | printed | the lens table of Example 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.7 | mm | 0.051 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 18.81 | mm | 0.0752 | printed | the lens table of Example 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.7 | mm | 0.051 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 30.72 | mm | 0.123 | printed | the lens table of Example 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.7 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07515352-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
