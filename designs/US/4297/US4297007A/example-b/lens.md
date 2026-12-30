# Camera lens, 5 elements, 16.8402 mm, f/1.75

- lens: US4297007A/example-b
- source: US4297007A
- example: Example B in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.8402
- f_number: 1.75
- half_field_deg: 11.96
- wavelength_um: 0.5876
- reading: AI

## Description

A movie camera lens by Polaroid, from the patent "Optical apparatus and method for changing a zoom
camera to a fixed focus camera". The moving parts of the zoom lens are taken out. In their place
comes one thin plastic plate with an aspheric face. It has almost no power and corrects the
spherical aberration of the four glass lenses that stay.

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
- Half field: 11.96 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 254.334899 | 1.016 | 1.4917 / 57.2 | element 1 |
| 2 | 254 | 17.78 | air | asphere |
| 3 | infinity | 2.3114 | air | stop |
| 4 | 15.5956 | 3.2004 | 1.6911 / 54.8 | element 2 |
| 5 | -31.623 | 3.3782 | air |  |
| 6 | -11.43 | 1.016 | 1.7508 / 27.8 | element 3 |
| 7 | 12.192 | 0.5842 | air |  |
| 8 | -51.27498 | 2.54 | 1.6111 / 58.8 | element 4 |
| 9 | -14.6177 | 0.127 | air |  |
| 10 | 15.2146 | 3.2512 | 1.6111 / 58.8 | element 5 |
| 11 | -14.13256 | 11.6586 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -1 | 1.03845E-05 | 1.3987E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.8402 | mm | 0.0674 | printed | Example B in text.md |
| bf | paraxial focus from the last surface |  | 11.6586 | mm | 0.05 | printed | Example B in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent is in inches. All lengths are multiplied by 25.4: focal length 0.663 inches, back focal
  length 0.459 inches.
- The stop stands 0.700 inches behind the first element, as claim 6 says. The text says 0.791 inches
  here, which is the distance to the next lens.
- The text does not say which face of the first element is aspheric. The rear face is taken: with it
  the light on the axis is about five times as sharp as with the front face. Its term 0.05 Y^2 is
  written as a radius of 10 inches with K = -1, which is the same shape; the element then has no
  power, as the printed focal length asks.
- The four rear elements are the fixed last part of a zoom lens, whose moving parts are taken out.
  The camera is focused at a fixed finite distance that is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
