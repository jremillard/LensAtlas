# Fisheye lens for a camera, 0.945 mm, f/2.04, 213 degrees

- lens: US11561380B2/embodiment-3
- source: US11561380B2
- example: Third Embodiment in text.md
- type: fisheye lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.945
- f_number: 2.04
- half_field_deg: 106.5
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
- Half field: 106.5 degrees.
- Image: at the last surface.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.875 | 1.743 | 1.876 / 40.5 | element 1 |
| 2 | 2.752 | 1.773 | air |  |
| 3 | -23.346 | 0.6 | 1.546 / 56.2 | element 2, asphere |
| 4 | 1.542 | 1.033 | air | asphere |
| 5 | -12.117 | 1.412 | 1.641 / 23.9 | element 3, asphere |
| 6 | -2.01 | 0.248 | air | asphere |
| 7 | infinity | 0.129 | air | stop |
| 8 | 6.667 | 1.24 | 1.7 / 55.3 | element 4 |
| 9 | -2.411 | 0.104 | air |  |
| 10 | -4.19 | 0.5 | 1.641 / 23.9 | element 5, asphere |
| 11 | 1.458 | 1.912 | 1.546 / 56.2 | cemented, element 6, asphere |
| 12 | -1.894 | 0.05 | air | asphere |
| 13 | infinity | 0.88 | air |  |
| 14 | infinity | 0.7 | 1.5168 / 64.17 | flat glass |
| 15 | infinity | 0.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 7.72251E-06 | 0 | 0 | 0 |
| 4 | -1.50814 | 8.8401E-03 | 4.00497E-02 | -2.16892E-02 | -5.36846E-03 | 5.82333E-03 |
| 5 | 0 | -3.50614E-02 | 1.56806E-02 | -2.75038E-02 | 1.45123E-02 | 3.29581E-04 |
| 6 | 0 | 1.88613E-02 | 1.76225E-02 | -2.11391E-02 | -2.26131E-03 | 1.12143E-02 |
| 10 | 0 | 6.99611E-02 | -1.13182E-01 | 1.05786E-01 | -6.36463E-02 | 1.95813E-02 |
| 11 | 0.0732395 | 6.053E-01 | -8.02068E-01 | 5.06018E-01 | -1.54055E-01 | 1.16737E-02 |
| 12 | -1.2712 | 3.3229E-02 | -2.77814E-02 | 3.5079E-02 | -1.6737E-02 | 3.88748E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | printed as f0 | 0.945 | mm | 0.002 | printed | Third Embodiment in text.md |
| fL1 | focal length of the first lens | alone in air | -4.49 | mm | 0.005 | printed | Third Embodiment in text.md |
| fL12 | focal length of lenses 1 and 2 | alone in air | -1.319 | mm | 0.003 | printed | Third Embodiment in text.md |
| fL56 | focal length of the cemented lens 5 and 6 | alone in air | 6.27 | mm | 0.05 | printed | Third Embodiment in text.md |
| fR | focal length of lenses 4 to 6, behind the stop | alone in air | 2.832 | mm | 0.005 | printed | Third Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed largest field is 213 degrees, so light comes in from slightly behind the lens. Such
  rays must start in front of the first surface, not at its vertex plane.
- The glass of the filter and of the cover is not printed. With a BK7 plate (1.5168) of 0.7 mm the
  image falls close to the last surface.
- Beams at 0, 20, 40, 60 and 75 degrees meet within 0.0016 mm (rms) at 95 percent of the aperture.
- The aspheric table counts the last three surfaces as 11 to 13. By their radii they are surfaces 10
  to 12.
- The table was read by an AI from the text of the patent and traced before it was taken.
