# Camera lens, 3 elements, 4.32 mm, f/4

- lens: US6992840B2/example-2
- source: US6992840B2
- example: Example 2, tables 4 to 6 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.32
- f_number: 4
- half_field_deg: 30.3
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
- Half field: 30.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 3.146 | 1 | 1.713 / 53.9 | element 1 |
| 3 | 12.111 | 1.1 | air |  |
| 4 | -1.55 | 1.1 | 1.50914 / 56.4 | element 2, asphere |
| 5 | -1.345 | 0.2 | air | asphere |
| 6 | 2.182 | 1 | 1.50914 / 56.4 | element 3, asphere |
| 7 | 1.45 | 1.158 | air | asphere |
| 8 | infinity | 0.5 | 1.5168 / 64.2 | filter |
| 9 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -6.2121236 | -1.421075E-01 | 4.92583E-02 | -1.896358E-03 | -1.048479E-03 | 1.270435E-05 |
| 5 | -0.6119161 | -9.013852E-03 | 9.477626E-03 | 4.045367E-03 | -4.583173E-04 | 1.708697E-05 |
| 6 | -8.1022434 | -5.224621E-02 | 2.471356E-02 | -5.362617E-03 | 3.412775E-04 | 1.368477E-05 |
| 7 | -4.9418225 | -4.667482E-02 | 1.469927E-02 | -2.8585E-03 | 2.157729E-04 | -2.586001E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.32 | mm | 0.0173 | printed | Example 2, tables 4 to 6 in text.md |
| bf | paraxial focus from the last surface |  | 0.3 | mm | 0.02592 | printed | Example 2, tables 4 to 6 in text.md |
| xp | exit pupil from the image plane |  | -5.3 | mm | 0.02 | printed | Example 2, first of its tables in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The formula of the patent has a constant epsilon that is 1 for a sphere. The conic constant here
  is one less.
- The table was read by an AI from the text of the patent and traced before it was taken.
