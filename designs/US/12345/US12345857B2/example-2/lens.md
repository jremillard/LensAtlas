# Wide-angle lens, 7 elements, 13.09 mm, f/2.88

- lens: US12345857B2/example-2
- source: US12345857B2
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.09
- f_number: 2.88
- half_field_deg: 31.08
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Canon from a patent on optical systems. It has 7 elements and 8 aspheric
surfaces. The focal length is 13.09 mm at f/2.88, with a half field of 31.08 degrees.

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
- Half field: 31.08 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.021 | 0.61 | 1.816 / 46.6 | element 1 |
| 2 | 9.865 | 1 | air |  |
| 3 | infinity | 0.75 | air |  |
| 4 | 6.384 | 0.91 | 1.90043 / 37.4 | element 2 |
| 5 | -35.714 | 0.22 | 1.75211 / 25 | element 3 |
| 6 | 5.076 | 1.18 | air |  |
| 7 | -16.521 | 0.87 | 1.6501 / 21.5 | element 4, asphere |
| 8 | -21.442 | 1.18 | air | asphere |
| 9 | -7.208 | 0.99 | 1.6356 / 23.9 | element 5, asphere |
| 10 | -6.993 | 0.17 | air | asphere |
| 11 | 5.928 | 0.92 | 1.5311 / 55.9 | element 6, asphere |
| 12 | 11.152 | 0.65 | air | asphere |
| 13 | 16.662 | 0.75 | 1.535 / 56 | element 7, asphere |
| 14 | 7.305 | 4.88 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 7 | 0 | -6.66583E-03 | 9.69171E-04 | -4.03272E-04 | 8.79337E-05 | -6.17014E-06 | 0 |
| 8 | 0 | -4.77623E-03 | 4.25204E-04 | -1.64811E-04 | 3.15736E-05 | -1.59846E-06 | 0 |
| 9 | -14.1036 | 8.94812E-03 | -1.68586E-03 | 1.57237E-04 | -6.42994E-06 | 8.59335E-08 | 0 |
| 10 | -4.59613 | 5.05734E-03 | -7.80669E-04 | 6.43193E-05 | -2.10462E-06 | 1.30611E-08 | 0 |
| 11 | 0 | -1.05053E-02 | 4.81059E-04 | -1.61741E-05 | -3.75795E-07 | 4.18961E-08 | -7.14086E-10 |
| 12 | 0 | -5.20687E-03 | 1.4408E-04 | -1.64974E-06 | -2.80569E-07 | 1.62436E-08 | -2.08518E-10 |
| 13 | 0 | -6.27407E-03 | 9.12346E-05 | 8.33783E-06 | -2.48711E-07 | -1.08995E-09 | 5.50477E-11 |
| 14 | 0 | -8.64112E-03 | 3.5252E-04 | -1.18418E-05 | 2.99352E-07 | -4.50466E-09 | 2.14589E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.09 | mm | 0.0524 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 4.88 | mm | 0.02 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
