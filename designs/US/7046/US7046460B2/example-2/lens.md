# Camera lens, 3 elements, 3.79 mm, f/2.92

- lens: US7046460B2/example-2
- source: US7046460B2
- example: Example 2 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.79
- f_number: 2.92
- half_field_deg: 31.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Corporation from the patent "Image-formation optical system, and imaging
system". It has 3 elements and 4 aspheric surfaces. The focal length is 3.79 mm at f/2.92, with a
half field of 31.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | 1.313 | 0.84 | 1.50913 / 56.2 | element 1, asphere |
| 3 | 1.488 | 0.14 | air |  |
| 4 | 2.106 | 0.8 | 1.50913 / 56.2 | element 2 |
| 5 | -5.751 | 0.38 | air | asphere |
| 6 | -11.293 | 0.93 | 1.57268 / 33.51 | element 3, asphere |
| 7 | 2.159 | 0.5 | air | asphere |
| 8 | infinity | 0.5 | 1.51633 / 64.14 | filter |
| 9 | infinity | 0.2034768 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -3.44484E-02 | -5.44446E-05 | 0 |
| 5 | 4.258 | -1.33824E-01 | 4.3833E-02 | 0 |
| 6 | 0 | -3.99293E-01 | 2.75894E-02 | -5.61639E-02 |
| 7 | -16.238 | -7.90754E-02 | 1.64359E-02 | -1.28594E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.79 | mm | 0.018 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no image distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
