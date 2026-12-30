# Fisheye lens for a camera, 0.914 mm, f/2, 215 degrees

- lens: US11561380B2/embodiment-1
- source: US11561380B2
- example: First Embodiment in text.md
- type: fisheye lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.914
- f_number: 2
- half_field_deg: 107.5
- wavelength_um: 0.5876
- reading: AI

## Description

Small fisheye lens for a car or watch camera that sees more than a half sphere. By NIDEC SANKYO
CORPORATION, from the patent "Wide-angle lens capable of suppressing multiple reflection between the
second lens and the third lens". Two glass and four plastic lenses; the last two are cemented. The
patent is about the curve of the faces between the first two lenses, which keeps light from going
back and forth there and making ghost pictures.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 107.5 degrees.
- Image: at the last surface.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.08 | 1.73 | 1.876 / 40.5 | element 1 |
| 2 | 2.63 | 1.538 | air |  |
| 3 | -17.806 | 0.6 | 1.546 / 56.2 | element 2, asphere |
| 4 | 1.534 | 1.147 | air | asphere |
| 5 | -17.529 | 1.58 | 1.641 / 23.9 | element 3, asphere |
| 6 | -1.948 | 0.23 | air | asphere |
| 7 | infinity | 0.06 | air | stop |
| 8 | 6.89 | 1.24 | 1.7 / 55.3 | element 4 |
| 9 | -2.42 | 0.064 | air |  |
| 10 | -3.775 | 0.5 | 1.641 / 23.9 | element 5, asphere |
| 11 | 1.329 | 1.912 | 1.546 / 56.2 | cemented, element 6, asphere |
| 12 | -1.962 | 0.05 | air | asphere |
| 13 | infinity | 0.88 | air |  |
| 14 | infinity | 0.7 | 1.5168 / 64.17 | flat glass |
| 15 | infinity | 0.07 | air |  |
| 16 | infinity | 0.001 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.60936E-02 | -5.9909E-03 | 2.21927E-04 | 3.66687E-05 | -4.60173E-06 |
| 4 | -0.466402 | 5.00065E-02 | 6.04932E-02 | -3.50474E-02 | 3.14135E-02 | -1.09696E-02 |
| 5 | 0 | -3.53407E-02 | 2.08968E-02 | -1.44401E-02 | -7.06547E-04 | 1.64926E-03 |
| 6 | 0 | 2.09869E-02 | 3.19045E-03 | -1.01598E-02 | 5.85313E-03 | -4.48093E-04 |
| 10 | 0 | 7.66279E-02 | -1.53653E-01 | 1.41002E-01 | -7.70197E-02 | 1.91731E-02 |
| 11 | 0.0476358 | 6.24629E-01 | -9.08358E-01 | 5.6871E-01 | -1.66042E-01 | 3.29393E-03 |
| 12 | -1.2063 | 2.28623E-02 | -3.2688E-02 | 3.86973E-02 | -1.89499E-02 | 4.11829E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | printed as f0 | 0.914 | mm | 0.002 | printed | First Embodiment in text.md |
| fL1 | focal length of the first lens | alone in air | -4.197 | mm | 0.005 | printed | First Embodiment in text.md |
| fL12 | focal length of lenses 1 and 2 | alone in air | -1.283 | mm | 0.003 | printed | First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed largest field is 215 degrees, so light comes in from slightly behind the lens. Such
  rays must start in front of the first surface, not at its vertex plane.
- The glass of the filter and of the cover is not printed. With a BK7 plate (1.5168) of 0.7 mm the
  image falls on the last surface to 0.001 mm.
- Beams at 0, 20, 40, 60 and 75 degrees meet within 0.0016 mm (rms) at 95 percent of the aperture.
- The index of the last lens is printed as 1.488. With it the focal length is 1.033 (printed 0.914),
  the image lies 0.3 mm behind its place and the beams spread by 0.06 mm. With 1.546, the plastic of
  the other examples with the same Abbe number, f = 0.9139, the image falls on its place and the
  beams meet to 0.001 mm. So 1.546 is used. The focal lengths printed for this lens alone (2.006)
  and for its groups (15.769, 3.456) were calculated with 1.488 and are left out below.
- The table was read by an AI from the text of the patent and traced before it was taken.
