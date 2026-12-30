# Camera lens, 3 elements, 4.35 mm, f/3.95

- lens: US6992840B2/example-1
- source: US6992840B2
- example: Example 1, tables 1 to 3 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.35
- f_number: 3.95
- half_field_deg: 30.2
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
- Half field: 30.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 2.1 | 1.013 | 1.497 / 81.6 | element 1 |
| 3 | -31.041 | 0.84 | air |  |
| 4 | -1.307 | 1.09 | 1.50914 / 56.4 | element 2, asphere |
| 5 | -1.415 | 0.1 | air | asphere |
| 6 | 2.62 | 1.045 | 1.50914 / 56.4 | element 3, asphere |
| 7 | 1.573 | 0.783 | air | asphere |
| 8 | infinity | 0.75 | 1.5168 / 64.2 | filter |
| 9 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -2.601355 | -1.37308E-01 | 9.60919E-02 | 2.12247E-02 | -4.22257E-02 | 1.27642E-02 |
| 5 | -0.599466 | -7.26779E-02 | 6.58986E-02 | 7.94791E-03 | -4.8927E-03 | 3.64561E-04 |
| 6 | -3.811586 | -1.35551E-01 | 4.8056E-02 | -6.45932E-03 | -1.63678E-04 | 5.90135E-05 |
| 7 | -1.386796 | -1.25179E-01 | 2.67731E-02 | -4.08565E-03 | 4.37659E-04 | -2.92016E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.35 | mm | 0.0174 | printed | Example 1, tables 1 to 3 in text.md |
| bf | paraxial focus from the last surface |  | 0.3 | mm | 0.0261 | printed | Example 1, tables 1 to 3 in text.md |
| xp | exit pupil from the image plane |  | -4.41 | mm | 0.02 | printed | Example 1, first of its tables in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The formula of the patent has a constant epsilon that is 1 for a sphere. The conic constant here
  is one less.
- The table was read by an AI from the text of the patent and traced before it was taken.
