# Camera lens, 3 elements, 4.35 mm, f/3.96

- lens: US6992840B2/example-3
- source: US6992840B2
- example: Example 3, tables 7 to 9 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.35
- f_number: 3.96
- half_field_deg: 30.4
- wavelength_um: 0.5876
- reading: AI

## Description

A small camera lens by Nidec Copal for phones, from the patent "Photographing lens". Behind the stop
stand a glass lens with spherical faces that hardly spreads the colors, and two aspheric plastic
lenses. The path from the stop to the picture is short, 1.3 times the focal length.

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
- Half field: 30.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | 2.1 | 1.032 | 1.497 / 81.6 | element 1 |
| 3 | -22.79 | 0.821 | air |  |
| 4 | -1.318 | 1.097 | 1.50914 / 56.4 | element 2, asphere |
| 5 | -1.155 | 0.1 | air | asphere |
| 6 | 4.766 | 1 | 1.50914 / 56.4 | element 3, asphere |
| 7 | 1.546 | 0.769 | air | asphere |
| 8 | infinity | 0.75 | 1.5168 / 64.2 | filter |
| 9 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -1.670092 | -1.12565E-01 | 1.23017E-01 | 1.5665E-02 | -5.99665E-02 | 1.96191E-02 |
| 5 | -0.823412 | -2.46163E-02 | 5.47524E-02 | 8.93677E-03 | -3.60461E-03 | -2.62376E-04 |
| 6 | -18.319785 | -9.52914E-02 | 3.61838E-02 | -5.35602E-03 | -7.28733E-05 | 4.65912E-05 |
| 7 | -2.122651 | -1.10829E-01 | 2.45901E-02 | -3.89719E-03 | 4.12155E-04 | -2.68544E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.35 | mm | 0.0174 | printed | Example 3, tables 7 to 9 in text.md |
| bf | paraxial focus from the last surface |  | 0.3 | mm | 0.0261 | printed | Example 3, tables 7 to 9 in text.md |
| xp | exit pupil from the image plane |  | -4.35 | mm | 0.02 | printed | Example 3, first of its tables in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The formula of the patent has a constant epsilon that is 1 for a sphere. The conic constant here
  is one less.
- The table was read by an AI from the text of the patent and traced before it was taken.
