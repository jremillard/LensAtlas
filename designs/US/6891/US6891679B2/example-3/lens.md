# Miniature camera lens with a fluid lens for focusing, 4.036 mm, f/2.88

- lens: US6891679B2/example-3
- source: US6891679B2
- example: Example 3 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.036
- f_number: 2.88
- wavelength_um: 0.5876
- reading: AI

## Description

A small camera lens by Konica Minolta Opto from the patent "Optical system and image pickup
apparatus", for phones. In front of three plastic lenses stands a fluid lens: water and oil between
two glass plates. A voltage bends the border between them, and so the camera focuses without moving
parts. The focal length is 4.036 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 2.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.403 | 0.5 | 1.51633 / 64.1 | sealing plate, element 1, asphere |
| 2 | infinity | 0.4 | 1.5151 / 41.5 | oil-like fluid, element 2 |
| 3 | 7.173 | 0.4 | 1.333 / 55 | water-like fluid, element 3 |
| 4 | infinity | 0.4 | 1.51633 / 64.1 | sealing plate, element 4 |
| 5 | 16.31 | 0.3 | air |  |
| 6 | 1.818 | 1 | 1.5318 / 56 | element 5, asphere |
| 7 | 3.713 | 0.25 | air | asphere |
| 8 | infinity | 0.62 | air | stop |
| 9 | -1.687 | 1.22 | 1.5318 / 56 | element 6, asphere |
| 10 | -0.9 | 0.1 | air | asphere |
| 11 | 6.8 | 0.78 | 1.583 / 30 | element 7, asphere |
| 12 | 1.534 | 1.728 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.697017 | -1.03035E-04 | 1.63059E-04 | -3.7285E-05 | 2.83449E-06 | 0 |
| 6 | 0.91572 | -3.857E-03 | 1.1925E-03 | 1.5434E-03 | -1.0585E-03 | 0 |
| 7 | 19.004 | 1.4293E-03 | 6.6467E-02 | -1.0545E-01 | -2.101E-02 | 0 |
| 9 | -0.19422 | -2.567E-02 | -2.352E-01 | 3.4025E-01 | -7.1481E-02 | 0 |
| 10 | -2.8233 | -2.1793E-01 | 1.3119E-01 | -8.5911E-02 | 2.6341E-02 | 6.505E-04 |
| 11 | -97.657 | -6.2544E-02 | 3.0029E-02 | -4.5729E-03 | -2.419E-04 | 5.366E-05 |
| 12 | -10.932 | -6.9262E-02 | 1.6497E-02 | -1.8007E-03 | -1.619E-05 | 1.1347E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.036 | mm | 0.0161 | printed | Example 3 in text.md |
| bf | paraxial focus from the last surface |  | 1.728 | mm | 0.01 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 3 is the border between two fluids. A voltage changes its radius, which focuses the camera
  without any moving part. This file is for a far object.
- For an object 50 mm in front of surface 1 the radius of surface 3 is 41.305. The patent prints a
  focal length of 3.889 mm for that, and the table gives 3.890; the image then lies 1.728 mm behind
  the last surface, where the sensor is (1.728 mm).
- The focal length of the fluid lens alone is printed as -189.32 mm for a far object and 64.761 mm
  for the near one. Both follow from the table.
- The diagonal of the picture is printed as 5.00 mm, so the half field is about 33 degrees.
- Check with real rays: at f/2.88 all light from the middle of the picture meets within 0.0011 mm of
  the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
