# Wide-angle end part of a holographic pattern projector, 364 nm

- lens: US5642209A/tail-364nm
- source: US5642209A
- example: Appendix, tail-end section for 363.789 nm, in text.md
- type: objective
- elements: 6
- surfaces: sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 104.2146
- half_field_deg: 24.4643
- wavelength_um: 0.363789
- reading: AI

## Description

A system that projects several laser beams into a light-sensitive plastic. Their interference writes
a honeycomb pattern, for eyeglass lenses that let light through only from the front. This is the end
part for ultraviolet light. It spreads the beams over a wide cone with even angles.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The refractive indices are those at 363.789 nm, as printed.

## System

- Object at infinity.
- Stop: 1 in front of surface 1.
- Entrance pupil diameter 1.8137.
- Half field: 24.4643 degrees.
- Image: surface 13, sphere with the radius -27.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.67004 | 2.538741 | 1.536451 | BK7 |
| 2 | -7.89432 | 0.625322 | air |  |
| 3 | -4.7879 | 1.823289 | 1.536451 | BK7 |
| 4 | -4.27228 | 0.441378 | air |  |
| 5 | -6.36524 | 1.8 | 1.536451 | BK7 |
| 6 | 12.6492 | 3.370817 | air |  |
| 7 | -3.09372 | 1.816353 | 1.536451 | BK7 |
| 8 | -9.8806 | 3.712793 | air |  |
| 9 | -6.28142 | 2 | 1.536451 | BK7 |
| 10 | -11.684 | 3.605108 | air |  |
| 11 | -10.50544 | 2.5 | 1.523762 | K10 |
| 12 | -14.7701 | 12.5 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 104.2146 | mm | 0.417 | printed | Appendix, tail-end section for 363.789 nm, in text.md |
| bf | paraxial image behind the last surface |  | 20.7579 | mm | 0.02 | printed | Appendix, tail-end section for 363.789 nm, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image surface is the curved surface that is exposed. The light is not focused there; the beams
  cross and interfere.
- The space behind surface 2 is printed 0.65322. It is 0.625322: with it the focal length
  (104.2149), the back focal length (20.7580) and the printed overall length of 25.2338 mm all come
  out. A digit was lost.
- The patent also prints pupils of 2.0939 and 2.8976 mm for the same lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
