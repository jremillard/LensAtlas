# Miniature camera lens, 3 elements, 4.95 mm, f/2.85

- lens: US7423817B2/embodiment-1
- source: US7423817B2
- example: Numerical embodiment 1, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.95
- f_number: 2.85
- half_field_deg: 31.255
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens for mobile phones by Sony Corporation from the patent "Image pickup lens and image
pickup device". It has 3 elements with 6 aspheric surfaces and a cover glass. The focal length is
4.95 mm at f/2.85, with a half field of 31.255 degrees.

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
- Half field: 31.255 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.89474 | 0.963884 | 1.58313 / 59.9 | element 1, asphere |
| 2 | 5.83313 | 0.273431 | air | asphere |
| 3 | infinity | 0.798057 | air | stop |
| 4 | -1.17555 | 0.74489 | 1.82114 / 24.06 | element 2, asphere |
| 5 | -2.15009 | 0.1 | air | asphere |
| 6 | 3.38558 | 1.517494 | 1.6935 / 53.2 | element 3, asphere |
| 7 | 325.838 | 2.030844 | air | asphere |
| 8 | infinity | 0.3 | 1.56883 / 56.0 | cover glass |
| 9 | infinity | 0.0171753 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.68903 | 1.61E-02 | 1.47E-03 | 1.91E-03 | -1.01E-03 | 0 | 0 | 0 | 0 |
| 2 | 25.40905 | -1.07E-02 | -2.74E-02 | 1.24E-02 | -1.1E-02 | 0 | 0 | 0 | 0 |
| 4 | -1.49646 | -5.21E-03 | -2.17E-01 | 3.84E-01 | -3.47E-01 | 1.23E-01 | 2.27E-09 | 3.23E-10 | 3.8E-11 |
| 5 | 0.853229 | -4.35E-02 | 4.61E-02 | -7.49E-03 | 3.09E-03 | 0 | 0 | 0 | 0 |
| 6 | -36.386 | -2.26E-02 | 6.11E-03 | -6.14E-04 | 2.18E-05 | 0 | 0 | 0 | 0 |
| 7 | -149773.5 | -1.7E-02 | -8.6E-04 | 2.79E-04 | -1.26E-05 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.95 | mm | 0.0198 | printed | lens table of Numerical embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The coefficients A1, A2, A3 and so on of the patent belong to r^4, r^6, r^8 and so on.
- The table does not print the distance from the cover glass to the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
