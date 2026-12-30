# Single-lens camera objective, 1 elements, 2.07 mm, f/2.94

- lens: US6888687B2/example-7
- source: US6888687B2
- example: Embodiment Example 7, in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.07
- f_number: 2.94
- half_field_deg: 32.0
- wavelength_um: 0.5876
- reading: AI

## Description

A very simple camera lens for a phone or small camera by Seiko Epson. It is a single thick plastic
or glass lens with an aperture stop far in front of it, so that the light falls steeply onto the
sensor. 1 aspheric surface. This is embodiment example 7.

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
| 1 | infinity | 0.952 | air | stop |
| 2 | 1.91 | 2.186 | 1.492 / 57.4 | element 1 |
| 3 | -1.364 | 1.261 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.614 | 8.85213E-02 | -3.89825E-02 | 2.82994E-02 | -1.16049E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.07 | mm | 0.0145 | printed | Tables 1 to 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal length is up to 0.6 % longer than the printed one, which has three digits.
  The picture is sharp to a few µm at the printed distance over the whole field, which supports the
  table.
- Surface 1 is a sphere, and this example has no cover glass. The printed total length 4.40 fits.
- The table was read by an AI from the text of the patent and traced before it was taken.
