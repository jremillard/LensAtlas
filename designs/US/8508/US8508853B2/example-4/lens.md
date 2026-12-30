# Projection lens, 5 elements, 1 mm, f/2.2

- lens: US8508853B2/example-4
- source: US8508853B2
- example: Example 4, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.2
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujifilm from the patent "Projection lens and projection-type display
apparatus". It has 5 elements with 4 aspheric surfaces. The focal length is 1 mm at f/2.2, with a
half field of 29 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.658 | 0.21 | 1.491 / 57.6 | asphere |
| 2 | 1.026 | 1.28 | air | asphere |
| 3 | -40.487 | 0.178 | 1.713 / 53.9 |  |
| 4 | -1.561 | 0.06 | air |  |
| 5 | infinity | 1.557 | air | stop |
| 6 | 5.154 | 0.404 | 1.491 / 57.6 | asphere |
| 7 | -1.463 | 0.011 | air | asphere |
| 8 | -9.178 | 0.071 | 1.8052 / 25.4 |  |
| 9 | 1.652 | 0.438 | 1.5891 / 61.1 |  |
| 10 | -2.121 | 0.72 | air |  |
| 11 | infinity | 1.367 | 1.5163 / 64.1 | plane plate |
| 12 | infinity | 0.001375154 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -4.14851 | -6.61968E-02 | 2.8187E+00 | -4.66732E+00 | 2.98682E-01 | 1.6542E+00 | 3.63951E+00 | 1.33482E+00 | -9.82329E-02 | -1.30654E+01 | -1.25728E+01 | 6.09613E+00 | -3.42693E-02 | 1.28975E+02 | -1.28972E+02 |
| 2 | -1.30846 | -2.37276E-03 | 2.68695E+00 | -9.66343E-01 | -8.6782E+00 | 7.44644E+00 | 9.67244E+00 | 8.41488E+00 | -4.35324E+00 | -3.7446E+01 | -1.10756E+02 | 1.19027E+02 | 4.76426E+02 | -1.64398E+03 | 1.79235E+03 |
| 6 | 0 | 0 | -6.79485E-02 | 1.73525E-02 | -6.76742E-02 | 7.5316E-01 | -3.71098E+00 | 6.36458E+00 | -3.91416E+00 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 4.22498E-02 | 1.05454E-01 | 1.66447E-01 | -1.13876E+00 | 8.10652E-01 | 1.21274E+00 | -1.5005E+00 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
