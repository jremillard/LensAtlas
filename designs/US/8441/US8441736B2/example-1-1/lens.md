# Projection lens, 5 elements, 1 mm, f/1.4

- lens: US8441736B2/example-1-1
- source: US8441736B2
- example: Example 1 1, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujifilm from the patent "Lens for projection and projection-type display
apparatus". It has 5 elements with 4 aspheric surfaces. The focal length is 1 mm at f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.751 behind surface 4, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.792 | 0.15 | 1.491 / 57.6 | asphere |
| 2 | 0.583 | 1.96 | air | asphere |
| 3 | 2.109 | 0.27 | 1.7859 / 44.2 |  |
| 4 | -9.876 | 1.6 | air |  |
| 5 | -0.916 | 0.06 | 1.8052 / 25.4 |  |
| 6 | 3.642 | 0.02 | air |  |
| 7 | 5.233 | 0.41 | 1.713 / 53.9 |  |
| 8 | -1.196 | 0.1 | air |  |
| 9 | 1.708 | 0.65 | 1.491 / 57.6 | asphere |
| 10 | -1.491 | 0.46 | air | asphere |
| 11 | infinity | 1.54 | 1.5163 / 64.1 | plane plate |
| 12 | infinity | -0.007066786 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.0611E-01 | -3.2988E-02 | -9.2965E-01 | 2.052E+00 | -5.823E-02 | -3.4154E+00 | 3.555E+00 | -1.2508E+00 | 3.1021E-02 | 1.8385E-02 | 9.2787E-03 | 4.2787E-03 |
| 2 | -1 | -2.1362E-01 | -9.0597E-02 | -2.4703E-02 | -6.0849E-01 | 2.0005E+00 | 1.8197E+00 | -7.6066E+00 | 5.2825E+00 | -3.2058E-01 | -1.899E-01 | -1.0001E-01 | -4.8906E-02 |
| 9 | 0 | 0 | -6.8274E-02 | -3.4926E-02 | 6.6632E-02 | -3.463E-02 | -3.5487E-02 | 3.3322E-03 | 1.8266E-02 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | 4.519E-02 | 6.2052E-02 | -9.7362E-02 | 7.7395E-03 | 3.4726E-02 | 5.2465E-04 | -1.4037E-02 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.01 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The spaces are printed with two decimals only, so the calculated focal length can differ by up to
  1 %.
- Stop: the text says that the display side is telecentric. The stop is put where a ray that is
  parallel to the axis there crosses the axis.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
