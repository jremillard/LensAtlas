# Hybrid plastic lens that keeps its focus with temperature, 4.76 mm, f/1.9

- lens: US5260828A/fig-7
- source: US5260828A
- example: Lens 80 of FIG. 7, in text.md
- type: objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 4.7578
- f_number: 1.9
- wavelength_um: 0.815
- reading: AI

## Description

A lens of one plastic element with an aspheric front and fine diffractive grooves on its back, by
Polaroid. Heat makes the plastic part weaker and the grooves balance it. So its focus stays to 1
part in 10,000 between 0 and 40 degrees C.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The diffractive grooves are given as in the patent: a layer without thickness of the index 10001
  between surface 2 and surface 3. It bends light like the grooves at 0.815 µm. The path that the
  grooves add is 10000 times the distance between the two surfaces.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter 2.5.
- Half field: 1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.2547799 | 0.5 | 1.4934 | acrylic, asphere |
| 2 | 8.9876678 | 0 | 10001 | thin layer that stands for the grooves |
| 3 | 8.9908936 | 4.9993 | air | asphere |

Materials are given by their refractive index.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 9.56778E-03 | 7.5001E-04 |
| 3 | 0 | 4.17578E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7578 | mm | 0.019 | printed | Lens 80 of FIG. 7, in text.md |
| bf | paraxial image behind the last surface |  | 4.9993 | mm | 0.02 | printed | table for 20 °C, text.md: BFL |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the index of the plastic is printed 1.495400. With 1.4934 the printed focal length and
  back focus follow to four digits, with 1.4954 both are 0.4 percent too long.
- Ray trace: with the full aperture of 2.5 mm the path difference is 0.02 wavelengths, so the
  aspheric terms are right.
- The table prints curvatures. The radii here are 1 / curvature.
- The printed last distance 5.006346 is another one than the back focus 4.9993 in the table for 20
  °C.
- The table was read by an AI from the text of the patent and traced before it was taken.
