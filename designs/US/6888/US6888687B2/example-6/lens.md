# Single-lens camera objective, 1 elements, 2.08 mm, f/2.91

- lens: US6888687B2/example-6
- source: US6888687B2
- example: Embodiment Example 6, in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.08
- f_number: 2.91
- half_field_deg: 32.0
- wavelength_um: 0.5876
- reading: AI

## Description

A very simple camera lens for a phone or small camera by Seiko Epson. It is a single thick plastic
or glass lens with an aperture stop far in front of it, so that the light falls steeply onto the
sensor. 2 aspheric surfaces. This is embodiment example 6.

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
- Half field: 32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.75 | air | stop |
| 2 | -100 | 3.5 | 1.620 / 60.3 | element 1, asphere |
| 3 | -1.295 | 1.374 | air | asphere |
| 4 | infinity | 0.55 | 1.522 / 59.5 | cover glass |
| 5 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.32107E-01 | 1.63508E-02 | -1.31053E-01 | 0 |
| 3 | -0.671 | 3.05881E-02 | -3.06978E-03 | 2.82739E-04 | 3.87651E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.08 | mm | 0.0146 | printed | Tables 1 to 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal length is up to 0.6 % longer than the printed one, which has three digits.
  The picture is sharp to a few µm at the printed distance over the whole field, which supports the
  table.
- The table prints three numbers for surface 1 in the form of the aspheric terms and no conic
  constant. They are read as A4, A6 and A8; with them the picture is sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
